# 03｜OpenAI-Agents-SDK · 审批中断和嵌套执行

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　2.2 2.10 3.4 3.5　 **核查方式**　静态追踪　 **日期**　2026-12-25

## 执行路径

Runner 管理当前 Agent 与轮次。一次运行能返回最终结果，也能停在待审批项。工具执行器在单次调用中处理审批分支，拒绝也要关联原调用，避免孤立回执。

```mermaid
flowchart TD
  N0["Runner.run"]
  N1["轮次处理"]
  N0 --> N1
  N2["工具审批"]
  N1 --> N2
  N3["RunState"]
  N2 --> N3
  N4["批准或拒绝"]
  N3 --> N4
  N5["继续执行"]
  N4 --> N5

```

## 状态与失败边界

将运行状态与工具结果分开序列化。嵌套工具被阻塞时，外层调用负责恢复入口，已经成功的并行兄弟仍有可复用输出。解除阻塞仅允许继续，工具本身仍会失败。

## 测试证据与局限

上游 blocked_nested_approval 用例要求保留并行分支结果。另一用例显式区分解除阻塞与执行成功，并检查旧审批项。静态追踪，未启动 Runner。

## 自研实验与验收

把批准记录与结果记录分表。测试两分支一条已完成、另一条等待，恢复后工具报错。预期前者调用计数为一，后者状态失败，父任务不得标为完成。

## 核对入口

- [openai/openai-agents-python · e5a888cede](https://github.com/openai/openai-agents-python/tree/e5a888ceded8764b2186fd73dd65f072955cc588) · [发行记录 v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)

`src/agents/run.py`　[run.py L347](https://github.com/openai/openai-agents-python/blob/e5a888ceded8764b2186fd73dd65f072955cc588/src/agents/run.py#L347) · [run.py L764](https://github.com/openai/openai-agents-python/blob/e5a888ceded8764b2186fd73dd65f072955cc588/src/agents/run.py#L764)

`src/agents/run_internal/tool_execution.py`　[tool_execution.py L1982](https://github.com/openai/openai-agents-python/blob/e5a888ceded8764b2186fd73dd65f072955cc588/src/agents/run_internal/tool_execution.py#L1982) · [tool_execution.py L2023](https://github.com/openai/openai-agents-python/blob/e5a888ceded8764b2186fd73dd65f072955cc588/src/agents/run_internal/tool_execution.py#L2023) · [tool_execution.py L2078](https://github.com/openai/openai-agents-python/blob/e5a888ceded8764b2186fd73dd65f072955cc588/src/agents/run_internal/tool_execution.py#L2078)

`src/agents/run_state.py`　[run_state.py L1745](https://github.com/openai/openai-agents-python/blob/e5a888ceded8764b2186fd73dd65f072955cc588/src/agents/run_state.py#L1745) · [run_state.py L2345](https://github.com/openai/openai-agents-python/blob/e5a888ceded8764b2186fd73dd65f072955cc588/src/agents/run_state.py#L2345)

`tests/test_blocked_tool_approval.py`　[test_blocked_tool_approval.py L116](https://github.com/openai/openai-agents-python/blob/e5a888ceded8764b2186fd73dd65f072955cc588/tests/test_blocked_tool_approval.py#L116) · [test_blocked_tool_approval.py L174](https://github.com/openai/openai-agents-python/blob/e5a888ceded8764b2186fd73dd65f072955cc588/tests/test_blocked_tool_approval.py#L174)
