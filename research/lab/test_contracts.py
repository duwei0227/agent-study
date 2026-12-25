"""Offline comparisons. All model traffic is intercepted by MockTransport."""
import asyncio
import json
from typing import TypedDict

import httpx2
import pytest
from anthropic import Anthropic
from openai import OpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command


@pytest.mark.parametrize("provider", ["openai", "anthropic"])
def test_wire_roles(provider):
    sent = []

    def record(request):
        sent.append((request.url.path, json.loads(request.content)))
        return httpx2.Response(400, json={"error": {"message": "offline fixture"}})

    with httpx2.Client(transport=httpx2.MockTransport(record)) as client:
        args = dict(api_key="offline", base_url=("https://fixture.invalid/v1/" if provider == "openai" else "https://fixture.invalid/"),
                    http_client=client, max_retries=0)
        if provider == "openai":
            from openai import BadRequestError
            with pytest.raises(BadRequestError):
                OpenAI(**args).responses.create(
                    model="fixture", instructions="rule", input=[
                        {"type": "function_call_output", "call_id": "t1", "output": "ok"}])
            path, body = sent[0]
            assert path == "/v1/responses" and body["instructions"] == "rule"
            assert body["input"][0]["call_id"] == "t1"
        else:
            from anthropic import BadRequestError
            with pytest.raises(BadRequestError):
                Anthropic(**args).messages.create(
                    model="fixture", system="rule", max_tokens=64, messages=[
                        {"role": "user", "content": [
                            {"type": "tool_result", "tool_use_id": "t1", "content": "ok"}]}])
            path, body = sent[0]
            assert path == "/v1/messages" and body["system"] == "rule"
            assert body["messages"][0]["content"][0]["tool_use_id"] == "t1"
        assert len(sent) == 1


def test_node_reentry():
    class State(TypedDict):
        approved: bool

    seen = []

    def ask(state):
        seen.append("entered")
        decision = interrupt("save?")
        seen.append("returned")
        return {"approved": decision}

    graph = StateGraph(State)
    graph.add_node("ask", ask)
    graph.add_edge(START, "ask")
    graph.add_edge("ask", END)
    app = graph.compile(checkpointer=InMemorySaver())
    cfg = {"configurable": {"thread_id": "r1"}}
    app.invoke({"approved": False}, cfg)
    assert seen == ["entered"]
    assert app.invoke(Command(resume=True), cfg)["approved"]
    assert seen == ["entered", "entered", "returned"]


def test_parallel_order():
    async def run():
        ready = asyncio.Event()
        done = []

        async def tool(i):
            if i == 0:
                await ready.wait()
            done.append(i)
            ready.set()
            return i

        outputs = await asyncio.gather(tool(0), tool(1))
        assert done == [1, 0] and outputs == [0, 1]

    asyncio.run(run())


class Host:
    """Course experiment inspired by plugin hosts, with independent local policy."""
    def __init__(self, entries):
        self.tools = dict(entries)
        self.history = []

    def prepare(self):
        return tuple(sorted(self.tools))

    def dispatch(self, declared, name):
        if name not in declared or name not in self.tools:
            raise PermissionError(name)
        return self.tools[name]()

    def finish(self, message, persist):
        seq = persist(message)
        self.history.append((seq, message))


def test_catalog_is_stable_and_revocation_wins():
    calls = []
    entries = [("query", lambda: calls.append("query")), ("edit", lambda: calls.append("edit"))]
    host = Host(entries)
    declared = host.prepare()
    assert declared == Host(reversed(entries)).prepare()
    del host.tools["edit"]
    with pytest.raises(PermissionError):
        host.dispatch(declared, "edit")
    assert not calls


def test_failed_commit_is_not_a_finished_message():
    def fail(message):
        raise OSError("write failed")

    host = Host([])
    with pytest.raises(OSError):
        host.finish("draft", fail)
    assert host.history == []
    host.finish("retry", lambda message: 1)
    assert host.history == [(1, "retry")]
