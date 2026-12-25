# 05｜Claude-Code与Agent-SDK · 客户端控制通道

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　2.10 3.6 3.7　 **核查方式**　SDK 权限用例　 **日期**　2026-12-25

## 执行路径

SDK 连接选项先处理 can_use_tool，控制通道接收请求后调用 answer_permission_request。控制消息和面向用户的文本流分别处理，审批事件不能当作普通模型回复。

```mermaid
flowchart TD
  N0["客户端配置"]
  N1["回调注册"]
  N0 --> N1
  N2["控制请求"]
  N1 --> N2
  N3["权限结果"]
  N2 --> N3
  N4["返回控制通道"]
  N3 --> N4

```

## 状态与失败边界

配置阶段拒绝相冲突的提示方式，回调必须返回明确类型。Claude Code 公开类型还把 PreToolUse 的输入改写与权限决定分开表达。两处是不同层的接口，不能据此推断闭源运行时内部顺序。

## 测试证据与局限

实跑 SDK 0.2.205 的 test_permissions.py，4 项通过。包括无回调拒绝、普通布尔值不合格、冲突配置和标准输入输出路由。未运行 Claude Code 产品或远端会话。

## 自研实验与验收

实现控制事件与展示事件两个消费者。断开 UI 后保留待决请求，只有带正确标识、权限和最终参数的结果可以继续。把回调异常作为拒绝记录。

## 核对入口

- [anthropics/claude-agent-sdk-python · 6194733ee0](https://github.com/anthropics/claude-agent-sdk-python/tree/6194733ee06e0a032d1c34afaafe0363d23aeb1e) · [发行记录 v0.2.205](https://github.com/anthropics/claude-agent-sdk-python/releases/tag/v0.2.205)
- [anthropics/claude-code · 49394378c5](https://github.com/anthropics/claude-code/tree/49394378c5431239292cd9091db22e319cd18b45) · [发行记录 v2.1.358](https://github.com/anthropics/claude-code/releases/tag/v2.1.358)

`src/claude_agent_sdk/_internal/client.py`　[client.py L81](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/client.py#L81) · [client.py L143](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/client.py#L143)

`src/claude_agent_sdk/_internal/query.py`　[query.py L863](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/query.py#L863)

`src/claude_agent_sdk/_internal/permissions.py`　[permissions.py L24](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/permissions.py#L24) · [permissions.py L50](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/src/claude_agent_sdk/_internal/permissions.py#L50)

`tests/test_permissions.py`　[test_permissions.py L29](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/tests/test_permissions.py#L29) · [test_permissions.py L42](https://github.com/anthropics/claude-agent-sdk-python/blob/6194733ee06e0a032d1c34afaafe0363d23aeb1e/tests/test_permissions.py#L42)

`mods/types/claude-code.d.ts`　[claude-code.d.ts L12826](https://github.com/anthropics/claude-code/blob/49394378c5431239292cd9091db22e319cd18b45/mods/types/claude-code.d.ts#L12826)
