# V3.0｜从源码到课程实验

[返回课程](../Agent-Study-课程规划.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

核查日期为 2026-12-25 UTC。阅读顺序建议从 [双厂商请求](14-跨框架架构对比.md) 开始，再读 Pi 的批内顺序、LangGraph 的恢复语义和 DeepSeek Harness 的插件边界。章节编号沿用 35 节规划。

项目报告关注一至两条对通用 Agent 最重要的路径。图中为概念时序，源码按文件和行号定位，测试与教学设计分别说明。固定提交代表核查时取得的源码快照，发行页单独列示。主分支代码可能超前于发行包。没有执行的路径不标为实测。

| 研究报告 | 追踪重点 | 证据范围 |
|---|---|---|
| [01-OpenAI-API与SDK](01-OpenAI-API与SDK.md) | 请求与响应流 | SDK 模拟请求 |
| [02-Claude-API与SDK](02-Claude-API与SDK.md) | 内容块流与适配边界 | SDK 模拟请求 |
| [03-OpenAI-Agents-SDK](03-OpenAI-Agents-SDK.md) | 审批中断和嵌套执行 | 静态追踪 |
| [04-Codex](04-Codex.md) | 回合、压缩与工具授权 | 静态追踪 |
| [05-Claude-Code与Agent-SDK](05-Claude-Code与Agent-SDK.md) | 客户端控制通道 | SDK 权限用例 |
| [06-Pi](06-Pi.md) | 工具并发与消息顺序 | 静态追踪与独立对照 |
| [07-MCP](07-MCP.md) | 能力发现与工具错误 | SDK 选测 |
| [08-Agent-Skills](08-Agent-Skills.md) | 技能目录与按需加载 | 参考库测试 |
| [09-LangGraph](09-LangGraph.md) | 中断恢复与节点重入 | 上游选测与节点实验 |
| [10-Deep-Agents](10-Deep-Agents.md) | 子任务继承与回传 | 静态追踪 |
| [11-Microsoft-Agent-Framework](11-Microsoft-Agent-Framework.md) | 并行汇合与工作流快照 | 静态追踪 |
| [12-OpenClaw](12-OpenClaw.md) | 主动任务的触发与投递 | 静态追踪 |
| [13-A2A](13-A2A.md) | 跨 Agent 任务与流式产物 | 双版本对照 |
| [16-DeepSeek-Harness](16-DeepSeek-Harness.md) | 插件组合与每步工具选择 | 预览源码与独立对照 |
| [17-LangChain](17-LangChain.md) | 中间件的嵌套与返回顺序 | 静态追踪 |


## 如何使用这些结论

- 课堂按当前官方稳定入口编程。源码中为理解状态变化而引用的私有函数只供定位，不导入课程工程。
- 规格、SDK 实现、主分支测试和独立实验分开记录。例如 A2A 新增测试在已发行包上未通过，详见第 13 篇。DeepSeek Harness 的预览接口不进入必修依赖。
- 实验使用 Python 3.12 和独立依赖环境。研究依赖与自研项目隔离。没有使用真实模型账户、启动外部产品、运行无人值守写入或验证生产可靠性。
- 本轮聚焦公开实现。厂商全量 API 索引、Codex 全部工具、Claude Code 非公开逻辑、OpenClaw 全部渠道和框架全套测试均不在验证结论内。
