# 从一次用户请求看懂 LLM 的输入与输出

> 昨天下午，生产环境的采购流程 10001 还在运行。今天早上，用户重新打开详情页，问 BPM 运维助手：“这个流程结束了吗？”

助手回答：“流程 10001 仍在运行，正在等待 ERP 回调。”

实例编号对了，节点也和昨天一样。你打开调用日志，却发现今天唯一一次状态查询超时了。

这条回答中，最容易漏过的错误只有一个字——**仍**。它把昨天的观测延伸到了现在。即使流程恰好还在运行，助手也没有足够的证据说出这个字。至于 ERP 是否发过回调，还需要另一组证据。

要定位问题，可以从一条请求里找出四样东西：应用拿到了什么，模型看到了什么，模型返回了什么，用户最终收到了什么。下面沿着这条请求逐步检查。文中的流程、日志与报文均为模拟数据。

## 一、从应用输入到模型输入

### 1. 用户只说了“这个”，实例编号从哪里来？

假设你在详情页上加了一个聊天框。打开流程 10001 和 10002 时，输入的都是同一句话。如果两个请求都只把这句话发给模型，模型就没有依据区分这两个页面。

后端通常掌握更多信息。要构建模型输入，第一步是决定哪些信息应该交给模型，哪些由程序自己使用。

| 应用可获得的信息 | 本次用途 | 如何处理 |
|---|---|---|
| 用户输入“这个流程结束了吗？” | 判断查询意图 | 传给模型 |
| 当前选中的实例 10001 | 确定“这个”指谁 | 服务端校验页面引用，绑定本次查询对象 |
| 登录身份、租户和操作权限 | 确认用户能否查看该实例 | 在服务端做对象级授权，凭证不进入提示词 |
| 当前环境为生产环境 | 避免查错环境 | 由后端确定数据源，向用户显示环境名称 |
| 昨天 15:30 查到 RUNNING | 说明历史状态 | 保留来源和观测时间，仅在允许展示时使用 |

这里有个值得做的接口设计选择。如果助手只服务于当前详情页，就可以定义一个无参工具 `get_current_process()`。它读取后端已绑定的实例。模型只需要判断是否调用，无须把页面上的实例编号再抄一遍。

如果用户明确要求“顺便查一下 10002”，这个工具的能力就不够了。应用可以提示用户切换页面，或者提供另一个支持按编号查询、独立校验权限的工具。不能查着 10001，回答的却是 10002。

### 2. 模型究竟看到了什么？

#### 2.1. 页面信息与工具定义

下面是这次调用的逻辑输入。字段用于说明信息流，不能直接当作某家模型 API 的请求体。

```json
{
  "instructions": "回答当前状态前先查询。查询失败时明确说明无法确认。",
  "page": {
    "environment": "生产",
    "selected_instance": "10001"
  },
  "user": "这个流程结束了吗？",
  "tools": [
    {
      "name": "get_current_process",
      "description": "读取本次请求绑定的流程实例的最新状态",
      "parameters": {
        "type": "object",
        "properties": {},
        "additionalProperties": false
      }
    }
  ]
}
```

模型现在有了两个线索。页面信息说明该查谁，工具定义说明怎样请求查询。**这段输入里仍然没有流程的当前状态。**

#### 2.2. 时间信息与历史记录

把用户问题换成“昨天这个流程结束了吗？”，需要分别解决两件事。

1. **昨天是哪一天？** 应用根据业务时区和请求时间计算日期范围。例如在上海时区，12 月 28 日发起查询，“昨天”对应 12 月 27 日零点到 28 日零点，包含起点、不含终点。
2. **那一天有没有发生结束事件？** 需要查历史事件或可信的结束时间。只查出今天的状态为已结束，无法区分昨天结束和今天凌晨结束。

模型能根据基准日期推算“昨天”，无法由此获得业务系统的历史记录。以 DeepSeek 为例，官方文档区分了网页端提供的日期信息和 API 调用方可显式传入的日期信息。[1] 排查自己的应用时，应查看实际发出的脱敏消息与工具记录。模型答对了日期，本身不能证明日期来自哪一层。

## 二、从模型输出到工具执行

### 1. 收到 Tool Call 时，查询执行到哪一步了？

假设模型返回下面的调用请求。我们把不同协议中的字段统一为一种便于阅读的内部表示。

```json
{
  "type": "tool_call",
  "call_id": "c17",
  "name": "get_current_process",
  "arguments": {}
}
```

此时可以确认模型提出了查询请求。至于服务端是否允许访问、BPM 是否收到请求、数据库查到了什么，都还没有答案。

对应用自己提供的函数，通常由应用执行。OpenAI 的函数调用指南将接收调用请求、在应用侧执行代码、传回结果分别列为独立步骤。[2] 服务商托管的工具可能由服务商执行，排查时要先弄清执行方。

### 2. 应用如何执行查询

```mermaid
sequenceDiagram
    participant U as 用户
    participant A as Agent 应用
    participant M as 语言模型
    participant B as BPM 查询服务
    U->>A: 这个流程结束了吗？
    A->>M: 问题、页面信息、工具定义
    M-->>A: 请求调用 get_current_process
    A->>A: 校验工具、参数与访问权限
    A->>B: 查询生产环境实例 10001
    alt 查询成功
        B-->>A: 状态、实例编号、观测时间
        A->>A: 核对查询对象并映射状态
        A-->>U: 展示查询结果和时间
    else 查询超时
        A-->>U: 说明无法确认，标明最近一次成功记录
    end
```

#### 2.1. 直接展示状态

图中，应用只调用了一次模型。对于“结束了吗”这样的状态查询，程序可以直接把状态码转换为用户能读懂的文字。

#### 2.2. 将查询结果交回模型

如果用户接着问“为什么还没结束”，应用可以把工具结果传回模型，让它判断还缺哪些证据。此时应保留工具调用与结果之间的对应关系。例如 DeepSeek Chat Completions 的工具消息使用 `tool_call_id` 标识它回应的是哪一次调用。[3]

**调用 ID 和实例 ID 解决不同的问题。** 同一个实例可以先查状态、再查历史，两次调用需要各自的标识。反过来，调用 ID 能对上，也不能替代对返回实例、环境和数据时间的检查。

## 三、从查询结果到用户回答

### 1. 三次请求，同一句话，三种回答

假设用户均有权查看实例 10001，最近一条历史记录是 12 月 27 日 15:30 的“运行中”。所有时间均为上海时间。

| 12 月 28 日发生了什么 | 可以怎么回答 | 不能推出什么 |
|---|---|---|
| 09:10 查询成功，状态为 COMPLETED | “截至今天 09:10，流程 10001 已完成。” | 具体几点完成，除非接口还返回了结束时间 |
| 只有历史记录，尚未执行新查询 | “最近一次记录是昨天 15:30，当时还在运行。” | 现在仍在运行。工具可用时应继续查 |
| 09:10 查询超时 | “今天 09:10 查询超时，暂时无法确认。昨天 15:30 的记录显示流程运行中。” | 流程异常、ERP 故障，或流程一定没有结束 |

第二种和第三种情况都缺当前状态，但处理方式不同。前者还有一步查询要做，后者已经发生执行故障。把两种情况都记录成“没有结果”，排障时就很难分清是模型没请求查询，还是工具执行失败。

还有一个例外。若本次访问被拒绝，应按当前权限决定能否展示历史记录，不能从会话缓存绕过授权。OWASP 建议由程序和下游系统执行授权检查，并在调用链中保留用户的权限范围。[4]

### 2. 离线实验：怎样拦住错误的“仍在运行”

#### 2.1. 分开处理当前结果与历史记录

下面只实现响应生成这一步。假设调用方已经完成授权，传入的成功结果来自本次请求，历史记录也已核对过归属。真实系统还需要检查数据源是否返回了过期缓存。

把代码保存为 `status_demo.py`，使用 Python 3.10 或更高版本运行 `python3 status_demo.py`。不依赖模型、网络或第三方库。

```python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Snapshot:
    instance: str
    environment: str
    status: str
    observed_at: str


def answer(target, outcome, current=None, history=None):
    labels = {"RUNNING": "运行中", "COMPLETED": "已完成"}

    def describe(row):
        if row is None or (row.environment, row.instance) != target:
            return None
        label = labels.get(row.status)
        if label is None:
            return None
        return f"{row.observed_at}，流程 {row.instance} {label}。"

    if outcome == "denied":
        return "当前无权查看该流程。"
    if outcome == "ok":
        fact = describe(current)
        return fact or "查询结果与目标不符或状态未知，无法确认。"
    if outcome not in {"pending", "timeout"}:
        return "查询异常，无法确认当前状态。"

    reason = "尚未查询" if outcome == "pending" else "查询超时"
    message = f"{reason}，无法确认当前状态。"
    old = describe(history)
    return message + (f"历史记录显示，{old}" if old else "")


target = ("prod", "10001")
old = Snapshot("10001", "prod", "RUNNING", "12月27日 15:30")
now = Snapshot("10001", "prod", "COMPLETED", "12月28日 09:10")

print(answer(target, "ok", current=now))
print(answer(target, "pending", history=old))
print(answer(target, "timeout", history=old))

assert "已完成" in answer(target, "ok", current=now)
assert "尚未查询" in answer(target, "pending", history=old)
assert "无法确认当前状态" in answer(target, "timeout", history=old)
assert "运行中" not in answer(target, "denied", history=old)
for wrong in (replace(now, instance="10002"),
              replace(now, environment="test"),
              replace(now, status="UNRECOGNIZED")):
    assert "无法确认" in answer(target, "ok", current=wrong)
```

#### 2.2. 对照三种查询结果

```text
12月28日 09:10，流程 10001 已完成。
尚未查询，无法确认当前状态。历史记录显示，12月27日 15:30，流程 10001 运行中。
查询超时，无法确认当前状态。历史记录显示，12月27日 15:30，流程 10001 运行中。
```

这段程序最重要的地方是分开传入 `current` 和 `history`。如果把两个参数合并成一个 `status`，后续代码就很容易写出 `current or history`。页面仍有值可显示，时间含义却丢了。把一次查询失败变成一条陈旧的成功响应，往往只需要这一行代码。

### 3. 怎样定位一次错误回答？

下次看到“助手说已完成，页面却显示运行中”，先沿着请求查四处。

| 检查位置 | 要找的证据 | 能定位的问题 |
|---|---|---|
| 应用输入 | 请求发出时的环境、租户和页面对象 | 用户切换标签页后，是否查错了实例 |
| 模型输入 | 脱敏后的实际消息、历史观测时间、可用工具 | 是否把旧状态写成了当前状态 |
| 模型输出与执行记录 | 调用 ID、执行结果、返回对象和观测时间 | 是否只生成了调用请求，或查询超时后仍用了缓存 |
| 应用输出 | 用户实际看到的文字和对应数据字段 | 是否在生成或展示时把状态翻译错了 |

回到开头，修复“仍在运行”最直接的办法，是让当前状态只能来自本次有效观测。查不到就保留未知，历史记录带时间单独展示。等用户追问原因时，再让模型基于已有证据提出可验证的假设。

这也解释了为什么一个简单的状态查询可以只调用一次模型，甚至在用户直接点击“刷新状态”时完全跳过模型。**判断一次请求是否完成，要看用户得到的结论能否追溯到足以支持它的证据。**

## 四、参考资料

1. [DeepSeek · 用户元信息标记](https://api-docs.deepseek.com/zh-cn/guides/latest_reminder/) — 网页端与 API 的日期信息来源。
2. [OpenAI · Function calling](https://developers.openai.com/api/docs/guides/function-calling) — 自定义函数的调用与执行流程。
3. [DeepSeek · Chat Completions API](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion/) — 工具消息与调用标识。
4. [OWASP · LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/) — 用户授权范围与执行前检查。
