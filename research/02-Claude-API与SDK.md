# 02｜Claude-API与SDK · 内容块流与适配边界

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　1.3 1.5 1.6 1.7　 **核查方式**　SDK 模拟请求　 **日期**　2026-12-25

## 执行路径

顶层 system 与 messages 分离。工具请求是 assistant 的 tool_use 块，结果作为 user 内的 tool_result 块返回，tool_use_id 连接两者。角色本身不足以区分用户意图和工具数据。

```mermaid
flowchart TD
  N0["Messages.stream"]
  N1["message_start"]
  N0 --> N1
  N2["内容块增量"]
  N1 --> N2
  N3["累积快照"]
  N2 --> N3
  N4["消息终态"]
  N3 --> N4

```

## 状态与失败边界

流处理要求先建立消息快照。input_json_delta 携带的片段可组成逐步可读的参数，累积器维护字节缓冲。中间出现可解析对象仍可能继续变化，直到块完整并经执行层检查才可调度。

## 测试证据与局限

上游 test_tool_use_invalid_json 要求异常输入抛错。本地 anthropic 2.25.0 在自定义根地址后追加 /v1/messages。沿用 OpenAI 实验的 /v1/ 基址得到 /v1/v1/messages，改为服务根地址后通过。

## 自研实验与验收

适配器持有端点拼接规则。统一层暴露结构化块与停止原因，保留未知事件供诊断。测试缺少起始事件、参数破损和同一条消息多个块，禁止将工具输出提升为系统规则。

## 核对入口

- [anthropics/anthropic-sdk-python · d95e7cfb36](https://github.com/anthropics/anthropic-sdk-python/tree/d95e7cfb36b3e0096bb969283ec6e069e849c8b1) · [发行记录 v2.25.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.25.0)

`src/anthropic/resources/messages/messages.py`　[messages.py L2184](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/resources/messages/messages.py#L2184)

`src/anthropic/lib/streaming/_messages.py`　[_messages.py L310](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/lib/streaming/_messages.py#L310) · [_messages.py L372](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/lib/streaming/_messages.py#L372) · [_messages.py L484](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/lib/streaming/_messages.py#L484) · [_messages.py L525](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/lib/streaming/_messages.py#L525)

`tests/lib/streaming/test_messages.py`　[test_messages.py L361](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/tests/lib/streaming/test_messages.py#L361) · [test_messages.py L407](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/tests/lib/streaming/test_messages.py#L407)

`src/anthropic/types/message_create_params.py`　[message_create_params.py L156](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/types/message_create_params.py#L156) · [message_create_params.py L200](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/types/message_create_params.py#L200) · [message_create_params.py L228](https://github.com/anthropics/anthropic-sdk-python/blob/d95e7cfb36b3e0096bb969283ec6e069e849c8b1/src/anthropic/types/message_create_params.py#L228)
