# 01｜OpenAI-API与SDK · 请求与响应流

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　1.3 1.5 1.6　 **核查方式**　SDK 模拟请求　 **日期**　2026-12-25

## 执行路径

从输入到可执行动作有两次身份映射。流内 output_index 找到对应输出条目，函数调用完成后业务回执才引用 call_id。文本增量另有 content_index。把所有增量拼成一个字符串会混合并发调用。

```mermaid
flowchart TD
  N0["应用输入"]
  N1["Responses.stream"]
  N0 --> N1
  N2["ResponseStreamState"]
  N1 --> N2
  N3["输出快照"]
  N2 --> N3
  N4["工具候选"]
  N3 --> N4

```

## 状态与失败边界

handle_event 更新快照并产生事件。函数参数增量针对指定输出累计，完成事件还会比对条目身份。部分内部消费路径会延后组装，外部代码应以完成条目为准。客户端关闭流释放资源，不能据此断言远端操作已撤销。

## 测试证据与局限

上游测试分别覆盖异步关闭和压缩后工具定义回放。本地 openai 3.76.1 的 HTTP 拦截实验确认基址带 /v1/ 时生成 /v1/responses，保留 instructions 与 call_id。模拟 400 只发一次。

## 自研实验与验收

按尝试号与输出索引缓存片段，终态再校验标识和 Schema。注入交错增量、条目身份改变和半途断开，预期错误条目零执行。保存原生条目方便排查，日志只保留脱敏投影。

## 核对入口

- [openai/openai-python · feea9da036](https://github.com/openai/openai-python/tree/feea9da036222246eecef6fcdd8778c57734be6b) · [发行记录 v3.76.1](https://github.com/openai/openai-python/releases/tag/v3.76.1)

`src/openai/resources/responses/responses.py`　[responses.py L380](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/src/openai/resources/responses/responses.py#L380)

`src/openai/lib/streaming/responses/_responses.py`　[_responses.py L301](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/src/openai/lib/streaming/responses/_responses.py#L301) · [_responses.py L431](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/src/openai/lib/streaming/responses/_responses.py#L431) · [_responses.py L493](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/src/openai/lib/streaming/responses/_responses.py#L493) · [_responses.py L498](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/src/openai/lib/streaming/responses/_responses.py#L498)

`tests/test_streaming.py`　[test_streaming.py L575](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/tests/test_streaming.py#L575)

`tests/lib/responses/test_compacted_tool_replay.py`　[test_compacted_tool_replay.py L34](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/tests/lib/responses/test_compacted_tool_replay.py#L34)

`src/openai/types/responses/response_create_params.py`　[response_create_params.py L112](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/src/openai/types/responses/response_create_params.py#L112) · [response_create_params.py L164](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/src/openai/types/responses/response_create_params.py#L164) · [response_create_params.py L289](https://github.com/openai/openai-python/blob/feea9da036222246eecef6fcdd8778c57734be6b/src/openai/types/responses/response_create_params.py#L289)
