"""Small test matrix for the selected upstream LangGraph tests."""
import pytest
from langgraph.checkpoint.memory import InMemorySaver


@pytest.fixture
def sync_checkpointer():
    return InMemorySaver()


@pytest.fixture
def async_checkpointer():
    return InMemorySaver()


@pytest.fixture
def durability():
    return "sync"


@pytest.fixture
def anyio_backend():
    return "asyncio"
