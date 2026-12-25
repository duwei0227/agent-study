# V3.2｜知识点归属与前置依赖

[书籍目录](README.md) · [归属原则及调整记录](decisions.md) · [源数据](topics.txt)

每一节是一个知识点的主讲位置。章内按节递进，首节列出来自其他章的直接前置。右栏仅列跨章直接复用，后续章节只讲新增问题。前置表示当前设计所需的教学基础，排在前面的其他篇可作为推荐顺序。

## 从原验收模块查找新章

| 原模块 | 新章（按授课顺序） |
|---|---|
| M1.1 LLM 基本原理与工作机制 | [1](README.md#ch-model)、[2](README.md#ch-token) |
| M1.2 模型能力与边界 | [3](README.md#ch-limits) |
| M1.3 API 与消息协议 | [4](README.md#ch-http)、[5](README.md#ch-roles)、[6](README.md#ch-params)、[7](README.md#ch-stream) |
| M1.4 Prompt Engineering | [8](README.md#ch-prompt)、[9](README.md#ch-peval) |
| M1.5 Structured Output 与 Function Calling | [10](README.md#ch-schema)、[11](README.md#ch-structured)、[12](README.md#ch-calls) |
| M1.6 Model Gateway | [15](README.md#ch-provider)、[16](README.md#ch-route)、[17](README.md#ch-gateway) |
| M1.7 多模态模型交互 | [13](README.md#ch-media)、[14](README.md#ch-generate) |
| M2.1 Agent 定义与架构 | [18](README.md#ch-patterns) |
| M2.2 Agent Loop | [19](README.md#ch-loop)、[24](README.md#ch-events)、[25](README.md#ch-runner) |
| M2.3 Tool System | [20](README.md#ch-tool)、[21](README.md#ch-discover)、[22](README.md#ch-execute)、[23](README.md#ch-parallel) |
| M2.4 MCP Client / Host / Server | [32](README.md#ch-protocol)、[33](README.md#ch-server)、[34](README.md#ch-client)、[35](README.md#ch-host) |
| M2.5 Context Engineering | [29](README.md#ch-context)、[30](README.md#ch-compact)、[31](README.md#ch-cache) |
| M2.6 Session & State | [26](README.md#ch-session)、[27](README.md#ch-snapshot) |
| M2.7 Memory | [38](README.md#ch-memory)、[39](README.md#ch-recall) |
| M2.8 RAG | [36](README.md#ch-vectors)、[37](README.md#ch-retriever)、[40](README.md#ch-ingest)、[41](README.md#ch-rank)、[42](README.md#ch-rag) |
| M2.9 Agent Skills | [43](README.md#ch-skills)、[44](README.md#ch-compose) |
| M2.10 Human-in-the-Loop | [45](README.md#ch-clarify)、[46](README.md#ch-approve) |
| M2.11 项目指令与工作区上下文 | [28](README.md#ch-rules) |
| M2.12 任务管理与 Plan Mode | [47](README.md#ch-plan)、[48](README.md#ch-replan)、[49](README.md#ch-core) |
| M3.1 Harness 架构 | [50](README.md#ch-harness)、[51](README.md#ch-backend) |
| M3.2 执行环境 | [56](README.md#ch-sandbox)、[57](README.md#ch-process) |
| M3.3 高阶任务规划 | [58](README.md#ch-dag)、[59](README.md#ch-workflow) |
| M3.4 SubAgent / Multi-Agent | [60](README.md#ch-delegate)、[61](README.md#ch-handoff)、[62](README.md#ch-a2a) |
| M3.5 Durable Execution | [63](README.md#ch-queue)、[64](README.md#ch-effect)、[65](README.md#ch-resume) |
| M3.6 插件扩展 | [52](README.md#ch-hooks)、[53](README.md#ch-plugins) |
| M3.7 权限与安全 | [54](README.md#ch-policy)、[55](README.md#ch-secrets) |
| M3.8 自进化 | [84](README.md#ch-experience)、[85](README.md#ch-review) |
| M3.9 可观测性与评测 | [66](README.md#ch-trace)、[67](README.md#ch-eval) |
| M3.10 CLI、HTTP API 与基础部署 | [86](README.md#ch-service)、[87](README.md#ch-feed)、[89](README.md#ch-config)、[90](README.md#ch-deploy) |
| M3.11 网络研究与外部工具 | [71](README.md#ch-api)、[72](README.md#ch-sql)、[73](README.md#ch-web)、[74](README.md#ch-research) |
| M3.12 浏览器与桌面操作 | [75](README.md#ch-browser)、[76](README.md#ch-desktop)、[77](README.md#ch-takeover) |
| M3.13 工作区变更与撤销 | [68](README.md#ch-workspace)、[69](README.md#ch-patch)、[70](README.md#ch-undo) |
| M3.14 数据分析与交付物管理 | [78](README.md#ch-analysis)、[79](README.md#ch-office)、[80](README.md#ch-artifact) |
| M3.15 调度与主动式任务 | [81](README.md#ch-schedule)、[82](README.md#ch-trigger)、[83](README.md#ch-notify) |
| M3.16 统一 Web 应用 | [88](README.md#ch-ui) |
| 综合 阶段三综合验收 | [91](README.md#ch-project)、[92](README.md#ch-failure)、[93](README.md#ch-accept) |

## 第1篇　LLM 基础与能力边界

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [1.1](README.md#ch-model) | 应用输入与模型输出 | 起点 | — |
| [1.2](README.md#ch-model) | 预训练和后训练的作用 | 1.1 | — |
| [1.3](README.md#ch-model) | Transformer、Attention 与上下文 | 1.2 | [2](README.md#ch-token) |
| [1.4](README.md#ch-model) | 自回归生成与事实边界 | 1.3 | [3](README.md#ch-limits) |
| [2.1](README.md#ch-token) | 分词器选择与版本记录 | 1.3 | — |
| [2.2](README.md#ch-token) | 编码、解码与分词差异 | 2.1 | — |
| [2.3](README.md#ch-token) | 输入长度与输出预留 | 2.2 | [6](README.md#ch-params) |
| [2.4](README.md#ch-token) | 超长资料的取舍 | 2.3 | [3](README.md#ch-limits) |
| [3.1](README.md#ch-limits) | 文本、多模态和推理任务 | 1.4、2.4 | — |
| [3.2](README.md#ch-limits) | Embedding 的语义与时效边界 | 3.1 | [36](README.md#ch-vectors) |
| [3.3](README.md#ch-limits) | Prefill、Decode 与首文本延迟 | 3.2 | — |
| [3.4](README.md#ch-limits) | 模型能力证据与选型 | 3.3 | [4](README.md#ch-http) |

## 第2篇　模型 API 与消息协议

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [4.1](README.md#ch-http) | 端点、版本与基址 | 3.4 | — |
| [4.2](README.md#ch-http) | 凭证和脱敏 | 4.1 | [32](README.md#ch-protocol) |
| [4.3](README.md#ch-http) | 原始请求与 SDK 序列化 | 4.2 | [5](README.md#ch-roles)、[10](README.md#ch-schema) |
| [4.4](README.md#ch-http) | 模拟传输与错误响应 | 4.3 | [7](README.md#ch-stream) |
| [5.1](README.md#ch-roles) | 系统规则与开发者指令 | 4.3 | — |
| [5.2](README.md#ch-roles) | 用户输入、助手历史与不可信资料 | 5.1 | [28](README.md#ch-rules) |
| [5.3](README.md#ch-roles) | 内容块、角色模板与序列化 | 5.2 | [8](README.md#ch-prompt)、[13](README.md#ch-media) |
| [5.4](README.md#ch-roles) | 本地历史与服务端会话关联 | 5.3 | [6](README.md#ch-params)、[12](README.md#ch-calls) |
| [6.1](README.md#ch-params) | 参数类型、默认值和互斥关系 | 5.4、2.3 | — |
| [6.2](README.md#ch-params) | 采样与推理控制 | 6.1 | [9](README.md#ch-peval) |
| [6.3](README.md#ch-params) | 输出条目、停止原因和截断 | 6.2 | [7](README.md#ch-stream)、[11](README.md#ch-structured) |
| [6.4](README.md#ch-params) | 输入输出计量与本地估算 | 6.3 | [17](README.md#ch-gateway) |
| [7.1](README.md#ch-stream) | Python 异步迭代与取消 | 6.3、4.4 | [23](README.md#ch-parallel) |
| [7.2](README.md#ch-stream) | SSE 字节切分和事件解码 | 7.1 | — |
| [7.3](README.md#ch-stream) | 按条目聚合文本与状态 | 7.2 | [12](README.md#ch-calls) |
| [7.4](README.md#ch-stream) | CLI 对话与连接清理 | 7.3 | [14](README.md#ch-generate)、[87](README.md#ch-feed) |

## 第3篇　Prompt Engineering

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [8.1](README.md#ch-prompt) | 目标与完成条件 | 5.3 | — |
| [8.2](README.md#ch-prompt) | 背景、示例与输出约束 | 8.1 | [11](README.md#ch-structured) |
| [8.3](README.md#ch-prompt) | 模板变量与资料分隔 | 8.2 | — |
| [8.4](README.md#ch-prompt) | 处理资料中的冲突指令 | 8.3 | [9](README.md#ch-peval) |
| [9.1](README.md#ch-peval) | 建立正例和反例 | 8.4、6.2 | — |
| [9.2](README.md#ch-peval) | 零样本与少样本对照 | 9.1 | — |
| [9.3](README.md#ch-peval) | 字段准确性与无依据填值 | 9.2 | — |
| [9.4](README.md#ch-peval) | 提示版本与回归样本 | 9.3 | [17](README.md#ch-gateway)、[67](README.md#ch-eval) |

## 第4篇　结构化输出与工具调用

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [10.1](README.md#ch-schema) | Python 类型标注与数据模型 | 4.3 | — |
| [10.2](README.md#ch-schema) | 必填、空值与枚举 | 10.1 | — |
| [10.3](README.md#ch-schema) | 嵌套对象与额外字段 | 10.2 | — |
| [10.4](README.md#ch-schema) | 厂商支持的 Schema 子集 | 10.3 | [11](README.md#ch-structured) |
| [11.1](README.md#ch-structured) | 约束最终输出 | 10.4、6.3、8.2 | — |
| [11.2](README.md#ch-structured) | 解析与类型验证 | 11.1 | [13](README.md#ch-media) |
| [11.3](README.md#ch-structured) | 跨字段语义检查 | 11.2 | [22](README.md#ch-execute) |
| [11.4](README.md#ch-structured) | 失败分类与有限修复 | 11.3 | [12](README.md#ch-calls) |
| [12.1](README.md#ch-calls) | 函数描述与选择策略 | 11.4、7.3、5.4 | — |
| [12.2](README.md#ch-calls) | 参数增量和完整性 | 12.1 | — |
| [12.3](README.md#ch-calls) | 调用标识与结果内容块 | 12.2 | — |
| [12.4](README.md#ch-calls) | 并行回执与推理模型续接 | 12.3 | [15](README.md#ch-provider)、[19](README.md#ch-loop) |

## 第5篇　多模态模型交互

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [13.1](README.md#ch-media) | 格式、大小与来源标记 | 5.3、11.2 | — |
| [13.2](README.md#ch-media) | 原生内容块和文件引用 | 13.1 | — |
| [13.3](README.md#ch-media) | OCR 与视觉理解 | 13.2 | — |
| [13.4](README.md#ch-media) | 页码、区域和时间段证据 | 13.3 | [14](README.md#ch-generate)、[40](README.md#ch-ingest)、[76](README.md#ch-desktop) |
| [14.1](README.md#ch-generate) | 选择受支持的生成服务 | 13.4、7.4 | — |
| [14.2](README.md#ch-generate) | 处理媒体事件和失败 | 14.1 | — |
| [14.3](README.md#ch-generate) | 落盘与独立解码 | 14.2 | — |
| [14.4](README.md#ch-generate) | 生成接口封装 | 14.3 | [15](README.md#ch-provider)、[20](README.md#ch-tool) |

## 第6篇　Model Gateway

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [15.1](README.md#ch-provider) | 统一请求和能力对象 | 12.4、14.4 | — |
| [15.2](README.md#ch-provider) | 事件、结果与厂商扩展 | 15.1 | — |
| [15.3](README.md#ch-provider) | 两个真实适配器与模拟提供方 | 15.2 | — |
| [15.4](README.md#ch-provider) | 共享契约测试 | 15.3 | [16](README.md#ch-route)、[36](README.md#ch-vectors) |
| [16.1](README.md#ch-route) | 按任务筛选必需能力 | 15.4 | — |
| [16.2](README.md#ch-route) | 总超时与有限退避 | 16.1 | — |
| [16.3](README.md#ch-route) | 首包前切换与断流隔离 | 16.2 | — |
| [16.4](README.md#ch-route) | 重试标识与取消传播 | 16.3 | [17](README.md#ch-gateway) |
| [17.1](README.md#ch-gateway) | 价格来源与缓存计量 | 16.4、6.4、9.4 | [31](README.md#ch-cache) |
| [17.2](README.md#ch-gateway) | 双模型实测、首文本与总耗时 | 17.1 | [66](README.md#ch-trace) |
| [17.3](README.md#ch-gateway) | 费用上限与请求日志 | 17.2 | — |
| [17.4](README.md#ch-gateway) | 阶段一双适配器回放 | 17.3 | [18](README.md#ch-patterns) |

## 第7篇　Agent 基础架构与最小循环

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [18.1](README.md#ch-patterns) | 对话与任务的区别 | 17.4 | — |
| [18.2](README.md#ch-patterns) | 固定串联和条件路由 | 18.1 | — |
| [18.3](README.md#ch-patterns) | 工作流与自主选择 | 18.2 | — |
| [18.4](README.md#ch-patterns) | Agent、环境与宿主职责 | 18.3 | [19](README.md#ch-loop) |
| [19.1](README.md#ch-loop) | 观察与决策 | 18.4、12.4 | — |
| [19.2](README.md#ch-loop) | 单个只读函数调用 | 19.1 | — |
| [19.3](README.md#ch-loop) | 结果回填与反馈 | 19.2 | — |
| [19.4](README.md#ch-loop) | 最小循环和步数上限 | 19.3 | [20](README.md#ch-tool)、[25](README.md#ch-runner) |

## 第8篇　Tool System

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [20.1](README.md#ch-tool) | 输入输出契约 | 19.4、14.4 | — |
| [20.2](README.md#ch-tool) | 名称、版本和元数据 | 20.1 | — |
| [20.3](README.md#ch-tool) | 读写性质与权限声明 | 20.2 | — |
| [20.4](README.md#ch-tool) | 注册、冲突与移除 | 20.3 | [21](README.md#ch-discover)、[53](README.md#ch-plugins) |
| [21.1](README.md#ch-discover) | 目录与可见集合 | 20.4 | — |
| [21.2](README.md#ch-discover) | 搜索和候选排序 | 21.1 | [43](README.md#ch-skills) |
| [21.3](README.md#ch-discover) | 按需暴露详细定义 | 21.2 | — |
| [21.4](README.md#ch-discover) | 定义预算与漏选统计 | 21.3 | [22](README.md#ch-execute) |
| [22.1](README.md#ch-execute) | 执行前校验与默认拒绝 | 21.4、11.3 | [44](README.md#ch-compose) |
| [22.2](README.md#ch-execute) | 只读调用与受控模拟写入 | 22.1 | — |
| [22.3](README.md#ch-execute) | 超时、错误与可重试性 | 22.2 | — |
| [22.4](README.md#ch-execute) | 结果类型与大结果引用 | 22.3 | [23](README.md#ch-parallel)、[30](README.md#ch-compact)、[32](README.md#ch-protocol)、[71](README.md#ch-api) |
| [23.1](README.md#ch-parallel) | 独立查询和冲突写入 | 22.4、7.1 | — |
| [23.2](README.md#ch-parallel) | 并发上限与取消 | 23.1 | — |
| [23.3](README.md#ch-parallel) | 完成顺序与回填顺序 | 23.2 | — |
| [23.4](README.md#ch-parallel) | 操作标识与重复请求 | 23.3 | [24](README.md#ch-events)、[64](README.md#ch-effect) |

## 第9篇　Agent Runtime 与完整执行循环

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [24.1](README.md#ch-events) | Run、Turn、Step 与 Attempt | 23.4 | — |
| [24.2](README.md#ch-events) | 事件类型和允许的转换 | 24.1 | — |
| [24.3](README.md#ch-events) | 等待、拒绝与失败终态 | 24.2 | — |
| [24.4](README.md#ch-events) | 运行轨迹与工具关联 | 24.3 | [25](README.md#ch-runner)、[87](README.md#ch-feed) |
| [25.1](README.md#ch-runner) | 拆分决策与执行器 | 24.4、19.4 | — |
| [25.2](README.md#ch-runner) | 批内结果归并 | 25.1 | — |
| [25.3](README.md#ch-runner) | 用户纠正与取消时点 | 25.2 | — |
| [25.4](README.md#ch-runner) | 无进展检测和预算退出 | 25.3 | [26](README.md#ch-session)、[35](README.md#ch-host)、[45](README.md#ch-clarify) |

## 第10篇　Session 与 State

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [26.1](README.md#ch-session) | 会话和运行的关联 | 25.4 | — |
| [26.2](README.md#ch-session) | 本地事务与事件追加 | 26.1 | [72](README.md#ch-sql) |
| [26.3](README.md#ch-session) | 会话隔离和历史搜索 | 26.2 | [28](README.md#ch-rules)、[38](README.md#ch-memory) |
| [26.4](README.md#ch-session) | 并发版本检查 | 26.3 | [27](README.md#ch-snapshot) |
| [27.1](README.md#ch-snapshot) | 快照内容与事件游标 | 26.4 | — |
| [27.2](README.md#ch-snapshot) | 快照加增量恢复 | 27.1 | [29](README.md#ch-context)、[45](README.md#ch-clarify) |
| [27.3](README.md#ch-snapshot) | 只读回放与继续执行 | 27.2 | — |
| [27.4](README.md#ch-snapshot) | 创建与隔离分支 | 27.3 | [63](README.md#ch-queue) |

## 第11篇　Context Engineering

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [28.1](README.md#ch-rules) | 用户与项目规则来源 | 26.3、5.2 | — |
| [28.2](README.md#ch-rules) | 项目根和目录作用域 | 28.1 | — |
| [28.3](README.md#ch-rules) | 继承、覆盖与冲突 | 28.2 | — |
| [28.4](README.md#ch-rules) | 规则清单和缓存失效 | 28.3 | [29](README.md#ch-context)、[68](README.md#ch-workspace) |
| [29.1](README.md#ch-context) | 持久状态与可见输入 | 28.4、27.2 | — |
| [29.2](README.md#ch-context) | 固定开销和动态预算 | 29.1 | — |
| [29.3](README.md#ch-context) | 必保信息和候选排序 | 29.2 | — |
| [29.4](README.md#ch-context) | 检索、记忆与技能插槽 | 29.3 | [30](README.md#ch-compact)、[37](README.md#ch-retriever)、[38](README.md#ch-memory)、[43](README.md#ch-skills) |
| [30.1](README.md#ch-compact) | 裁剪与内容编辑 | 29.4、22.4 | — |
| [30.2](README.md#ch-compact) | 摘要和未决调用配对 | 30.1 | — |
| [30.3](README.md#ch-compact) | 外置结果与证据重取 | 30.2 | [42](README.md#ch-rag) |
| [30.4](README.md#ch-compact) | 压缩前后质量比较 | 30.3 | [31](README.md#ch-cache) |
| [31.1](README.md#ch-cache) | 计算复用、提示缓存和结果缓存 | 30.4、17.1 | — |
| [31.2](README.md#ch-cache) | 前缀布局与命中观测 | 31.1 | — |
| [31.3](README.md#ch-cache) | 按身份、数据版本失效 | 31.2 | [39](README.md#ch-recall) |
| [31.4](README.md#ch-cache) | Context Manager 集成 | 31.3 | [35](README.md#ch-host) |

## 第12篇　MCP

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [32.1](README.md#ch-protocol) | Host、Client 和 Server 的职责 | 22.4、4.2 | — |
| [32.2](README.md#ch-protocol) | JSON-RPC 请求与通知 | 32.1 | — |
| [32.3](README.md#ch-protocol) | 当前规范的能力发现和版本处理 | 32.2 | — |
| [32.4](README.md#ch-protocol) | stdio、Streamable HTTP 与认证 | 32.3 | [33](README.md#ch-server) |
| [33.1](README.md#ch-server) | 工具声明与执行结果 | 32.4 | — |
| [33.2](README.md#ch-server) | 资源定位与读取 | 33.1 | — |
| [33.3](README.md#ch-server) | 提示模板与参数 | 33.2 | — |
| [33.4](README.md#ch-server) | 协议错误和业务失败 | 33.3 | [34](README.md#ch-client) |
| [34.1](README.md#ch-client) | 进程与连接管理 | 33.4 | — |
| [34.2](README.md#ch-client) | 请求元数据与能力检查 | 34.1 | — |
| [34.3](README.md#ch-client) | 分页发现与调用关联 | 34.2 | — |
| [34.4](README.md#ch-client) | 取消、超时与清理 | 34.3 | [35](README.md#ch-host) |
| [35.1](README.md#ch-host) | 工具名称空间与注册 | 34.4、25.4、31.4 | — |
| [35.2](README.md#ch-host) | 资源和模板进入上下文 | 35.1 | — |
| [35.3](README.md#ch-host) | 权限过滤与失效处理 | 35.2 | — |
| [35.4](README.md#ch-host) | 多服务故障隔离 | 35.3 | [46](README.md#ch-approve) |

## 第13篇　检索基础设施

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [36.1](README.md#ch-vectors) | Embedding API 和批量编码 | 3.2、15.4 | — |
| [36.2](README.md#ch-vectors) | 向量维度与归一化 | 36.1 | — |
| [36.3](README.md#ch-vectors) | 余弦相似度和近邻 | 36.2 | — |
| [36.4](README.md#ch-vectors) | 向量索引与模型版本 | 36.3 | [37](README.md#ch-retriever) |
| [37.1](README.md#ch-retriever) | 词项匹配与关键词排序 | 36.4、29.4 | — |
| [37.2](README.md#ch-retriever) | 统一候选和来源标识 | 37.1 | — |
| [37.3](README.md#ch-retriever) | 访问范围与元数据过滤 | 37.2 | — |
| [37.4](README.md#ch-retriever) | 检索接口及空结果 | 37.3 | [39](README.md#ch-recall)、[40](README.md#ch-ingest) |

## 第14篇　Memory

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [38.1](README.md#ch-memory) | 工作状态和长期记忆的边界 | 26.3、29.4 | — |
| [38.2](README.md#ch-memory) | 事实、偏好与经验 | 38.1 | — |
| [38.3](README.md#ch-memory) | 候选提取、来源与确认 | 38.2 | — |
| [38.4](README.md#ch-memory) | 结构化写入与作用域 | 38.3 | [39](README.md#ch-recall) |
| [39.1](README.md#ch-recall) | 结构化读取和语义召回 | 38.4、37.4、31.3 | — |
| [39.2](README.md#ch-recall) | 时间冲突、去重与替代 | 39.1 | — |
| [39.3](README.md#ch-recall) | 遗忘、删除与索引同步 | 39.2 | — |
| [39.4](README.md#ch-recall) | 误写与漏召回评测 | 39.3 | [49](README.md#ch-core)、[84](README.md#ch-experience) |

## 第15篇　RAG 与知识系统

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [40.1](README.md#ch-ingest) | 文档解析与位置标注 | 37.4、13.4 | — |
| [40.2](README.md#ch-ingest) | 标题分块与定长分块 | 40.1 | — |
| [40.3](README.md#ch-ingest) | 重叠片段与去重 | 40.2 | — |
| [40.4](README.md#ch-ingest) | 增量索引和删除 | 40.3 | [41](README.md#ch-rank) |
| [41.1](README.md#ch-rank) | 多路候选召回 | 40.4 | — |
| [41.2](README.md#ch-rank) | 按名次融合 | 41.1 | — |
| [41.3](README.md#ch-rank) | 重排和证据选择 | 41.2 | — |
| [41.4](README.md#ch-rank) | 前 k 条证据命中分析 | 41.3 | [42](README.md#ch-rag) |
| [42.1](README.md#ch-rag) | 引用到主张的映射 | 41.4、30.3 | — |
| [42.2](README.md#ch-rag) | 冲突与无答案处理 | 42.1 | — |
| [42.3](README.md#ch-rag) | 有界改写和补查 | 42.2 | — |
| [42.4](README.md#ch-rag) | 检索与回答分层评测 | 42.3 | [49](README.md#ch-core)、[74](README.md#ch-research) |

## 第16篇　Agent Skills

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [43.1](README.md#ch-skills) | SKILL.md 目录与必填字段 | 29.4、21.2 | — |
| [43.2](README.md#ch-skills) | 元数据校验与候选描述 | 43.1 | — |
| [43.3](README.md#ch-skills) | 手动触发和自动匹配 | 43.2 | — |
| [43.4](README.md#ch-skills) | 渐进加载正文与资源 | 43.3 | [44](README.md#ch-compose) |
| [44.1](README.md#ch-compose) | 依赖与版本选择 | 43.4、22.1 | — |
| [44.2](README.md#ch-compose) | 组合顺序和循环检测 | 44.1 | [53](README.md#ch-plugins) |
| [44.3](README.md#ch-compose) | 脚本权限与禁用 | 44.2 | — |
| [44.4](README.md#ch-compose) | 诊断技能的缺信息分支 | 44.3 | [45](README.md#ch-clarify)、[84](README.md#ch-experience) |

## 第17篇　Human-in-the-Loop

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [45.1](README.md#ch-clarify) | 缺失信息与歧义识别 | 25.4、27.2、44.4 | — |
| [45.2](README.md#ch-clarify) | 生成最小追问 | 45.1 | — |
| [45.3](README.md#ch-clarify) | 待答事件与恢复 | 45.2 | — |
| [45.4](README.md#ch-clarify) | 用户纠正和超时退出 | 45.3 | [46](README.md#ch-approve) |
| [46.1](README.md#ch-approve) | 授权主体与参数快照 | 45.4、35.4 | — |
| [46.2](README.md#ch-approve) | 答复标识与有效期 | 46.1 | — |
| [46.3](README.md#ch-approve) | 拒绝、迟到和重复答复 | 46.2 | [54](README.md#ch-policy) |
| [46.4](README.md#ch-approve) | 通过 MCP 暴露受限任务 | 46.3 | [47](README.md#ch-plan) |

## 第18篇　Planning 与任务管理

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [47.1](README.md#ch-plan) | 任务分解与验收条件 | 46.4 | — |
| [47.2](README.md#ch-plan) | 清单和依赖表达 | 47.1 | [58](README.md#ch-dag) |
| [47.3](README.md#ch-plan) | Plan Mode 与执行模式 | 47.2 | — |
| [47.4](README.md#ch-plan) | 计划确认与动作批准的区别 | 47.3 | [48](README.md#ch-replan) |
| [48.1](README.md#ch-replan) | 计划版本和差异 | 47.4 | — |
| [48.2](README.md#ch-replan) | 受影响步骤与结果复用 | 48.1 | — |
| [48.3](README.md#ch-replan) | 进度和阻塞原因 | 48.2 | — |
| [48.4](README.md#ch-replan) | 逐项结果核查 | 48.3 | [49](README.md#ch-core) |
| [49.1](README.md#ch-core) | 统一入口和能力装配 | 48.4、39.4、42.4 | — |
| [49.2](README.md#ch-core) | 政策、偏好与项目规则协作 | 49.1 | — |
| [49.3](README.md#ch-core) | 压缩后等待并重启 | 49.2 | — |
| [49.4](README.md#ch-core) | 资料变化后的计划与审批 | 49.3 | [50](README.md#ch-harness) |

## 第19篇　Harness 与 Framework 架构

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [50.1](README.md#ch-harness) | 请求调用链与职责 | 49.4 | — |
| [50.2](README.md#ch-harness) | 状态所有者与副作用 | 50.1 | — |
| [50.3](README.md#ch-harness) | Agent、Runner 与 Toolkit 接口 | 50.2 | — |
| [50.4](README.md#ch-harness) | Runtime 和 Backend 接口 | 50.3 | [51](README.md#ch-backend) |
| [51.1](README.md#ch-backend) | 显式依赖注入 | 50.4 | — |
| [51.2](README.md#ch-backend) | 组件生命周期 | 51.1 | — |
| [51.3](README.md#ch-backend) | 错误与取消契约 | 51.2 | — |
| [51.4](README.md#ch-backend) | 跨后端契约测试 | 51.3 | [52](README.md#ch-hooks)、[58](README.md#ch-dag)、[89](README.md#ch-config) |

## 第20篇　Middleware、Hooks 与插件系统

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [52.1](README.md#ch-hooks) | 事件通知和控制钩子 | 51.4 | — |
| [52.2](README.md#ch-hooks) | 中间件嵌套顺序 | 52.1 | [66](README.md#ch-trace) |
| [52.3](README.md#ch-hooks) | 短路、异常和资源清理 | 52.2 | — |
| [52.4](README.md#ch-hooks) | 参数改写与复查点 | 52.3 | [53](README.md#ch-plugins) |
| [53.1](README.md#ch-plugins) | 发现和兼容检查 | 52.4、20.4、44.2 | — |
| [53.2](README.md#ch-plugins) | 工具与技能扩展注册 | 53.1 | — |
| [53.3](README.md#ch-plugins) | 每步声明与实现版本 | 53.2 | — |
| [53.4](README.md#ch-plugins) | 禁用、卸载与资源释放 | 53.3 | [54](README.md#ch-policy) |

## 第21篇　权限与安全

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [54.1](README.md#ch-policy) | 身份验证与主体绑定 | 53.4、46.3 | — |
| [54.2](README.md#ch-policy) | 资源、目的地和动作 | 54.1 | — |
| [54.3](README.md#ch-policy) | 最小权限与会话隔离 | 54.2 | — |
| [54.4](README.md#ch-policy) | 最终参数和授权复核 | 54.3 | [55](README.md#ch-secrets)、[60](README.md#ch-delegate)、[69](README.md#ch-patch)、[81](README.md#ch-schedule) |
| [55.1](README.md#ch-secrets) | 跨组件信任边界 | 54.4 | — |
| [55.2](README.md#ch-secrets) | 执行器凭证注入 | 55.1 | — |
| [55.3](README.md#ch-secrets) | 工具输出中的提示注入 | 55.2 | — |
| [55.4](README.md#ch-secrets) | 审计记录与脱敏 | 55.3 | [56](README.md#ch-sandbox)、[71](README.md#ch-api)、[72](README.md#ch-sql) |

## 第22篇　执行环境与沙箱

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [56.1](README.md#ch-sandbox) | 工作区与隔离边界 | 55.4 | — |
| [56.2](README.md#ch-sandbox) | 路径和文件访问 | 56.1 | — |
| [56.3](README.md#ch-sandbox) | 环境变量及网络范围 | 56.2 | — |
| [56.4](README.md#ch-sandbox) | 不可用时默认拒绝 | 56.3 | [57](README.md#ch-process)、[75](README.md#ch-browser) |
| [57.1](README.md#ch-process) | 进程启动和输入 | 56.4 | — |
| [57.2](README.md#ch-process) | 输出、错误和退出码 | 57.1 | — |
| [57.3](README.md#ch-process) | 时限、取消与子进程 | 57.2 | — |
| [57.4](README.md#ch-process) | 大输出和临时文件清理 | 57.3 | [68](README.md#ch-workspace) |

## 第23篇　Workflow 与任务编排

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [58.1](README.md#ch-dag) | 节点输入输出契约 | 51.4、47.2 | — |
| [58.2](README.md#ch-dag) | 必要和可选依赖 | 58.1 | — |
| [58.3](README.md#ch-dag) | 环检测与可达性 | 58.2 | — |
| [58.4](README.md#ch-dag) | 就绪队列与并发调度 | 58.3 | [59](README.md#ch-workflow) |
| [59.1](README.md#ch-workflow) | 条件路由与分支 | 58.4 | — |
| [59.2](README.md#ch-workflow) | 并行汇合与结果缓冲 | 59.1 | [63](README.md#ch-queue) |
| [59.3](README.md#ch-workflow) | 评价、反思和有限修订 | 59.2 | — |
| [59.4](README.md#ch-workflow) | 局部重算和失败传播 | 59.3 | [60](README.md#ch-delegate) |

## 第24篇　SubAgent 与 Multi-Agent

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [60.1](README.md#ch-delegate) | 子 Agent 作为工具 | 59.4、54.4 | — |
| [60.2](README.md#ch-delegate) | 独立上下文与分叉 | 60.1 | — |
| [60.3](README.md#ch-delegate) | 权限收缩和预算分配 | 60.2 | — |
| [60.4](README.md#ch-delegate) | 允许回传的字段 | 60.3 | [61](README.md#ch-handoff)、[74](README.md#ch-research) |
| [61.1](README.md#ch-handoff) | 委派和控制权交接 | 60.4 | — |
| [61.2](README.md#ch-handoff) | 共享任务领取 | 61.1 | — |
| [61.3](README.md#ch-handoff) | 冲突证据与最终答复者 | 61.2 | — |
| [61.4](README.md#ch-handoff) | 交接上限与取消传播 | 61.3 | [62](README.md#ch-a2a)、[65](README.md#ch-resume) |
| [62.1](README.md#ch-a2a) | A2A 能力与任务标识 | 61.4 | — |
| [62.2](README.md#ch-a2a) | 上下文关联与状态更新 | 62.1 | — |
| [62.3](README.md#ch-a2a) | 产物事件与分块追加 | 62.2 | — |
| [62.4](README.md#ch-a2a) | 跨版本互操作样例 | 62.3 | [80](README.md#ch-artifact) |

## 第25篇　Durable Execution

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [63.1](README.md#ch-queue) | 入队和领取 | 59.2、27.4 | — |
| [63.2](README.md#ch-queue) | 限流与预算持久化 | 63.1 | — |
| [63.3](README.md#ch-queue) | 暂停、继续与取消 | 63.2 | — |
| [63.4](README.md#ch-queue) | 重复投递与消费去重 | 63.3 | [64](README.md#ch-effect)、[81](README.md#ch-schedule) |
| [64.1](README.md#ch-effect) | 操作意图与尝试记录 | 63.4、23.4 | — |
| [64.2](README.md#ch-effect) | 外部幂等和回执保存 | 64.1 | — |
| [64.3](README.md#ch-effect) | 写后失联与结果查证 | 64.2 | — |
| [64.4](README.md#ch-effect) | 未知状态与人工核对 | 64.3 | [65](README.md#ch-resume)、[70](README.md#ch-undo)、[77](README.md#ch-takeover)、[83](README.md#ch-notify) |
| [65.1](README.md#ch-resume) | 节点重入与未决写入 | 64.4、61.4 | — |
| [65.2](README.md#ch-resume) | 半满汇合缓冲恢复 | 65.1 | — |
| [65.3](README.md#ch-resume) | 待审批事件和授权时效 | 65.2 | — |
| [65.4](README.md#ch-resume) | 子任务恢复与合并 | 65.3 | [66](README.md#ch-trace)、[86](README.md#ch-service)、[92](README.md#ch-failure) |

## 第26篇　可观测性与评测

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [66.1](README.md#ch-trace) | 运行到调用的标识链 | 65.4、17.2、52.2 | — |
| [66.2](README.md#ch-trace) | 模型、工具和审批事件 | 66.1 | — |
| [66.3](README.md#ch-trace) | 延迟与成本归因 | 66.2 | — |
| [66.4](README.md#ch-trace) | 回放首个分歧点 | 66.3 | [67](README.md#ch-eval)、[84](README.md#ch-experience) |
| [67.1](README.md#ch-eval) | 正例、拒绝和无答案样本 | 66.4、9.4 | — |
| [67.2](README.md#ch-eval) | 工具、环境和成果分层断言 | 67.1 | — |
| [67.3](README.md#ch-eval) | 评分规则与人工抽检 | 67.2 | — |
| [67.4](README.md#ch-eval) | 故障注入和版本对照 | 67.3 | [85](README.md#ch-review)、[93](README.md#ch-accept) |

## 第27篇　工作区、文件与版本管理

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [68.1](README.md#ch-workspace) | 文件搜索和定位 | 57.4、28.4 | — |
| [68.2](README.md#ch-workspace) | Git 历史、索引与工作树 | 68.1 | — |
| [68.3](README.md#ch-workspace) | 未提交修改与基线快照 | 68.2 | [69](README.md#ch-patch)、[78](README.md#ch-analysis) |
| [69.1](README.md#ch-patch) | 局部编辑和补丁生成 | 68.3、54.4 | — |
| [69.2](README.md#ch-patch) | Diff 预览与审批 | 69.1 | — |
| [69.3](README.md#ch-patch) | 版本复查和应用 | 69.2 | — |
| [69.4](README.md#ch-patch) | 运行项目测试 | 69.3 | [70](README.md#ch-undo) |
| [70.1](README.md#ch-undo) | 反向补丁与任务边界 | 69.4、64.4 | — |
| [70.2](README.md#ch-undo) | 后续编辑冲突 | 70.1 | — |
| [70.3](README.md#ch-undo) | 不可逆动作的补偿说明 | 70.2 | [91](README.md#ch-project) |

## 第28篇　网络研究与外部工具

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [71.1](README.md#ch-api) | REST 请求与响应 | 55.4、22.4 | — |
| [71.2](README.md#ch-api) | OpenAPI 到最小工具描述 | 71.1 | — |
| [71.3](README.md#ch-api) | 目标限制与授权 | 71.2 | — |
| [71.4](README.md#ch-api) | 分页、限流和空页 | 71.3 | [73](README.md#ch-web)、[82](README.md#ch-trigger) |
| [72.1](README.md#ch-sql) | 只读连接与参数化查询 | 55.4、26.2 | — |
| [72.2](README.md#ch-sql) | 行数限制和截断信号 | 72.1 | — |
| [72.3](README.md#ch-sql) | 字段范围与结果验证 | 72.2 | [74](README.md#ch-research) |
| [73.1](README.md#ch-web) | 搜索词与候选来源 | 71.4 | — |
| [73.2](README.md#ch-web) | 网页抓取与正文提取 | 73.1 | [75](README.md#ch-browser) |
| [73.3](README.md#ch-web) | 来源时间与版本 | 73.2 | — |
| [73.4](README.md#ch-web) | 转载识别和去重 | 73.3 | [74](README.md#ch-research) |
| [74.1](README.md#ch-research) | 研究问题分解 | 73.4、72.3、42.4、60.4 | — |
| [74.2](README.md#ch-research) | 并行收集与来源台账 | 74.1 | — |
| [74.3](README.md#ch-research) | 冲突核对与有界补查 | 74.2 | — |
| [74.4](README.md#ch-research) | 逐段引用和 Markdown 交付 | 74.3 | [79](README.md#ch-office) |

## 第29篇　浏览器与桌面操作

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [75.1](README.md#ch-browser) | Playwright 与隔离上下文 | 73.2、56.4 | — |
| [75.2](README.md#ch-browser) | DOM、无障碍树和视觉定位 | 75.1 | — |
| [75.3](README.md#ch-browser) | 动态等待与动作条件 | 75.2 | [76](README.md#ch-desktop) |
| [75.4](README.md#ch-browser) | 表单、上传和下载 | 75.3 | [77](README.md#ch-takeover) |
| [76.1](README.md#ch-desktop) | 授权窗口和截图范围 | 75.3、13.4 | — |
| [76.2](README.md#ch-desktop) | 控件定位与输入 | 76.1 | — |
| [76.3](README.md#ch-desktop) | 动作后状态复查 | 76.2 | [77](README.md#ch-takeover) |
| [77.1](README.md#ch-takeover) | 暂停自动操作 | 76.3、75.4、64.4 | — |
| [77.2](README.md#ch-takeover) | 交还后重读页面 | 77.1 | — |
| [77.3](README.md#ch-takeover) | 提交前再次审批 | 77.2 | — |
| [77.4](README.md#ch-takeover) | 回执丢失时查证 | 77.3 | [91](README.md#ch-project) |

## 第30篇　数据分析与交付物管理

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [78.1](README.md#ch-analysis) | CSV、JSON 与 Excel | 68.3 | — |
| [78.2](README.md#ch-analysis) | 缺失、重复和单位 | 78.1 | — |
| [78.3](README.md#ch-analysis) | 统计口径与图表 | 78.2 | — |
| [78.4](README.md#ch-analysis) | 独立样本复算 | 78.3 | [79](README.md#ch-office) |
| [79.1](README.md#ch-office) | 表格与汇总工作簿 | 78.4、74.4 | — |
| [79.2](README.md#ch-office) | Word 与演示文稿 | 79.1 | — |
| [79.3](README.md#ch-office) | PDF 排版和引用 | 79.2 | — |
| [79.4](README.md#ch-office) | 重新打开与逐页检查 | 79.3 | [80](README.md#ch-artifact) |
| [80.1](README.md#ch-artifact) | 来源、任务与版本关联 | 79.4、62.4 | — |
| [80.2](README.md#ch-artifact) | 上传、预览和下载接口 | 80.1 | — |
| [80.3](README.md#ch-artifact) | 分块追加与扩展合并 | 80.2 | — |
| [80.4](README.md#ch-artifact) | 访问检查与交付前重验 | 80.3 | [83](README.md#ch-notify) |
| [80.5](README.md#ch-artifact) | 停止时的成果说明 | 80.4 | [86](README.md#ch-service) |

## 第31篇　主动式 Agent 与自动化

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [81.1](README.md#ch-schedule) | 一次性与 Cron 调度 | 63.4、54.4 | — |
| [81.2](README.md#ch-schedule) | 时区和错过触发 | 81.1 | — |
| [81.3](README.md#ch-schedule) | 运行重叠与补跑 | 81.2 | — |
| [81.4](README.md#ch-schedule) | 计划暂停、恢复与删除 | 81.3 | [82](README.md#ch-trigger) |
| [82.1](README.md#ch-trigger) | Webhook 来源核对 | 81.4、71.4 | — |
| [82.2](README.md#ch-trigger) | 触发标识与准入 | 82.1 | — |
| [82.3](README.md#ch-trigger) | 条件判断和变化检测 | 82.2 | [83](README.md#ch-notify) |
| [83.1](README.md#ch-notify) | 通知收件范围 | 82.3、64.4、80.4 | — |
| [83.2](README.md#ch-notify) | 应用内摘要与成果链接 | 83.1 | — |
| [83.3](README.md#ch-notify) | 投递记录与独立重试 | 83.2 | [88](README.md#ch-ui)、[92](README.md#ch-failure) |

## 第32篇　Agent 自进化

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [84.1](README.md#ch-experience) | 区分纠正、偏好和可复用步骤 | 39.4、44.4、66.4 | — |
| [84.2](README.md#ch-experience) | 重复经验提取 | 84.1 | — |
| [84.3](README.md#ch-experience) | 生成候选记忆与 Skill | 84.2 | — |
| [84.4](README.md#ch-experience) | 来源、适用范围与权限差异 | 84.3 | [85](README.md#ch-review) |
| [85.1](README.md#ch-review) | 留出样本与负例 | 84.4、67.4 | — |
| [85.2](README.md#ch-review) | 新旧版本对照 | 85.1 | — |
| [85.3](README.md#ch-review) | 人工批准和发布 | 85.2 | — |
| [85.4](README.md#ch-review) | 回退与实际加载核对 | 85.3 | [88](README.md#ch-ui) |

## 第33篇　应用交互层

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [86.1](README.md#ch-service) | 创建与幂等提交 | 65.4、80.5 | — |
| [86.2](README.md#ch-service) | 查询、批准和取消 | 86.1 | — |
| [86.3](README.md#ch-service) | 身份绑定和下载 | 86.2 | — |
| [86.4](README.md#ch-service) | 受理与任务终态 | 86.3 | [87](README.md#ch-feed) |
| [87.1](README.md#ch-feed) | 任务内序号与游标 | 86.4、7.4、24.4 | — |
| [87.2](README.md#ch-feed) | 临时输出和已提交事件 | 87.1 | — |
| [87.3](README.md#ch-feed) | 断线续读与快照补齐 | 87.2 | — |
| [87.4](README.md#ch-feed) | CLI 任务管理 | 87.3 | [88](README.md#ch-ui) |
| [88.1](README.md#ch-ui) | Web Chat 和历史搜索 | 87.4、83.3、85.4 | — |
| [88.2](README.md#ch-ui) | 模型、角色与记忆管理 | 88.1 | — |
| [88.3](README.md#ch-ui) | 工具、MCP 和技能启停 | 88.2 | — |
| [88.4](README.md#ch-ui) | 任务审批、文件与通知 | 88.3 | — |
| [88.5](README.md#ch-ui) | 多端并发和过期操作 | 88.4 | [89](README.md#ch-config) |

## 第34篇　部署与运行

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [89.1](README.md#ch-config) | 配置分层与密钥注入 | 88.5、51.4 | — |
| [89.2](README.md#ch-config) | 依赖锁定和构建 | 89.1 | — |
| [89.3](README.md#ch-config) | 存储目录与持久卷 | 89.2 | [90](README.md#ch-deploy) |
| [90.1](README.md#ch-deploy) | 容器启动与依赖检查 | 89.3 | — |
| [90.2](README.md#ch-deploy) | 健康和就绪探测 | 90.1 | — |
| [90.3](README.md#ch-deploy) | 优雅停止与恢复 | 90.2 | — |
| [90.4](README.md#ch-deploy) | 运行手册与故障演练 | 90.3 | [91](README.md#ch-project) |

## 第35篇　综合项目与最终验收

| 主讲节 | 知识点 | 直接前置节 | 跨章复用（章号） |
|---|---|---|---|
| [91.1](README.md#ch-project) | 联网调查和报告交付 | 90.4、77.4、70.3 | — |
| [91.2](README.md#ch-project) | 项目修改与精确撤销 | 91.1 | — |
| [91.3](README.md#ch-project) | 浏览器和桌面协作 | 91.2 | [92](README.md#ch-failure) |
| [92.1](README.md#ch-failure) | 持续监控与去重 | 91.3、83.3、65.4 | — |
| [92.2](README.md#ch-failure) | 丢失回执后的恢复和重连 | 92.1 | — |
| [92.3](README.md#ch-failure) | 知识更新与访问权撤回 | 92.2 | [93](README.md#ch-accept) |
| [93.1](README.md#ch-accept) | 冻结环境和样本 | 92.3、67.4 | — |
| [93.2](README.md#ch-accept) | 汇总分层断言与轨迹 | 93.1 | — |
| [93.3](README.md#ch-accept) | 记录失败、未验证项和适用边界 | 93.2 | — |
