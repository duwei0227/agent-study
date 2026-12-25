# 07｜MCP · 能力发现与工具错误

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　2.3 2.4 3.7　 **核查方式**　SDK 选测　 **日期**　2026-12-25

## 执行路径

2026-07-28 规范要求逐请求携带协议字段。客户端可以先查询服务端能力。Python SDK 的 discover 会采用返回结果，后续请求使用对应元数据。工具可见性仍受宿主授权控制。

```mermaid
flowchart TD
  N0["服务端能力查询"]
  N1["选择共同版本"]
  N0 --> N1
  N2["请求元数据"]
  N1 --> N2
  N3["tools/call"]
  N2 --> N3
  N4["结果分类"]
  N3 --> N4

```

## 状态与失败边界

SDK 对不支持版本错误取双方支持版本交集，存在共同版本时只重试一次。此策略属于 SDK 实现。网络超时不能解释为版本错误。调用得到的 isError 需与传输失败和协议错误分开处理。

## 测试证据与局限

mcp 2.4.1 的四个所选用例通过，覆盖调用元数据、发现结果应用和版本重试。测试使用模拟分派器等上游夹具，未验证真实远端授权或全部可选能力。

## 自研实验与验收

写两端契约测试。先确认 tools、resources、prompts，再按版本检查可选交互能力。模拟共同版本为空、权限过期、工具返回业务错误。只有能通过修改输入解决的错误才交给模型修正。

## 核对入口

- [modelcontextprotocol/modelcontextprotocol · 88fe441100](https://github.com/modelcontextprotocol/modelcontextprotocol/tree/88fe441100626c7a07778661ce13ae4491e116c9) · [发行记录 2026-07-28](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28)
- [modelcontextprotocol/python-sdk · 528341bdd3](https://github.com/modelcontextprotocol/python-sdk/tree/528341bdd3b0a60b68823050865b18243e6c49ac) · [发行记录 v2.4.1](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.1)

`docs/specification/2026-07-28/basic/index.mdx`　[index.mdx L376](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/88fe441100626c7a07778661ce13ae4491e116c9/docs/specification/2026-07-28/basic/index.mdx#L376)

`docs/specification/2026-07-28/server/tools.mdx`　[tools.mdx L137](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/88fe441100626c7a07778661ce13ae4491e116c9/docs/specification/2026-07-28/server/tools.mdx#L137) · [tools.mdx L169](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/88fe441100626c7a07778661ce13ae4491e116c9/docs/specification/2026-07-28/server/tools.mdx#L169) · [tools.mdx L770](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/88fe441100626c7a07778661ce13ae4491e116c9/docs/specification/2026-07-28/server/tools.mdx#L770)

`src/mcp/client/session.py`　[session.py L870](https://github.com/modelcontextprotocol/python-sdk/blob/528341bdd3b0a60b68823050865b18243e6c49ac/src/mcp/client/session.py#L870) · [session.py L915](https://github.com/modelcontextprotocol/python-sdk/blob/528341bdd3b0a60b68823050865b18243e6c49ac/src/mcp/client/session.py#L915) · [session.py L1153](https://github.com/modelcontextprotocol/python-sdk/blob/528341bdd3b0a60b68823050865b18243e6c49ac/src/mcp/client/session.py#L1153)

`tests/client/test_session.py`　[test_session.py L661](https://github.com/modelcontextprotocol/python-sdk/blob/528341bdd3b0a60b68823050865b18243e6c49ac/tests/client/test_session.py#L661) · [test_session.py L1537](https://github.com/modelcontextprotocol/python-sdk/blob/528341bdd3b0a60b68823050865b18243e6c49ac/tests/client/test_session.py#L1537) · [test_session.py L1569](https://github.com/modelcontextprotocol/python-sdk/blob/528341bdd3b0a60b68823050865b18243e6c49ac/tests/client/test_session.py#L1569)
