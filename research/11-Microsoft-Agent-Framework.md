# 11｜Microsoft-Agent-Framework · 并行汇合与工作流快照

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　3.3 3.4 3.5　 **核查方式**　静态追踪　 **日期**　2026-12-25

## 执行路径

考虑 A 和 B 同时向 C 供数。A 的结果已进入汇合缓冲，B 正等待用户回答。这时仅保存“当前节点 B”会丢失 A 的结果和待答事件。

```mermaid
flowchart TD
  N0["Workflow.run"]
  N1["超步执行"]
  N0 --> N1
  N2["收集执行器状态"]
  N1 --> N2
  N3["保存检查点"]
  N2 --> N3
  N4["加载"]
  N3 --> N4
  N5["恢复汇合"]
  N4 --> N5

```

## 状态与失败边界

运行器准备执行器状态，再由上下文创建检查点。恢复时加载存储，恢复执行器并应用检查点。检查点还保留前驱与 pending_request_info_events。源码内部边界仅作阅读定位，课程用公开工作流入口做对照。

## 测试证据与局限

上游测试分别覆盖内存中待答事件往返和半满 fan-in 缓冲恢复。仅静态核对，未运行完整工作流。

## 自研实验与验收

快照记录边缓冲、执行器状态、待答请求、剩余预算与前驱。恢复后只补 B，让 C 恰好收到 A 与 B 各一份输入。为汇合设置明确的必需与可选分支。

## 核对入口

- [microsoft/agent-framework · 7e23e3f1c7](https://github.com/microsoft/agent-framework/tree/7e23e3f1c7e8ef2f19169da71cc72cba02974731) · [发行记录 python-1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)

`python/packages/core/agent_framework/_workflows/_workflow.py`　[_workflow.py L714](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/agent_framework/_workflows/_workflow.py#L714) · [_workflow.py L744](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/agent_framework/_workflows/_workflow.py#L744) · [_workflow.py L769](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/agent_framework/_workflows/_workflow.py#L769)

`python/packages/core/agent_framework/_workflows/_runner.py`　[_runner.py L240](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/agent_framework/_workflows/_runner.py#L240) · [_runner.py L263](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/agent_framework/_workflows/_runner.py#L263) · [_runner.py L288](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/agent_framework/_workflows/_runner.py#L288) · [_runner.py L334](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/agent_framework/_workflows/_runner.py#L334)

`python/packages/core/agent_framework/_workflows/_checkpoint.py`　[_checkpoint.py L35](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/agent_framework/_workflows/_checkpoint.py#L35)

`python/packages/core/tests/workflow/test_checkpoint.py`　[test_checkpoint.py L991](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/tests/workflow/test_checkpoint.py#L991) · [test_checkpoint.py L1191](https://github.com/microsoft/agent-framework/blob/7e23e3f1c7e8ef2f19169da71cc72cba02974731/python/packages/core/tests/workflow/test_checkpoint.py#L1191)
