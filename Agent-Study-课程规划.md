# Agent Study｜学习地图与课程规划

# 课程总纲 V1.0

**目标：** 系统掌握 LLM 与 Agent 的通用原理，从零构建一个能力完整、可扩展、可测试、可部署的通用 Agent Framework 和 Agent Tool。生产可用性以明确的功能、可靠性和安全验收为准，而非宣称与成熟商业产品完全等价。

课程沿用一个持续演进的 Python 工程（依赖管理采用 uv），不把 LangChain 等 Agent 框架作为前三阶段的实现依赖；可以使用底层 SDK、协议库及必要的通用基础设施。业务适配（例如 BppPilot/飞书接入）留在课程之外。工程实践默认使用云端环境，不修改本机项目，暂不建立或连接 GitHub 仓库。

## 三阶段路线

```mermaid
flowchart TD
  A[阶段一：理解 LLM 与模型交互] --> B[交付：模型交互 SDK]
  B --> C[阶段二：实现通用 Agent 内核]
  C --> D[交付：可运行的 Agent Core]
  D --> E[阶段三：构建可部署的 Agent Framework]
  E --> F[交付：通用 Agent Tool 与验收报告]
  F --> G[后续：业务适配和深度优化]
```

# 阶段一｜LLM 基础与模型交互

**目标：** 理解 LLM 的输入、推理、输出及限制，完成统一模型交互 SDK。

## 1.1 LLM 原理

Token 与分词、Embedding、Attention、Transformer、位置编码、预训练与后训练、推理与采样。实践：用分词和简化概率实验观察输入、输出及 Token 数；以示意图解释注意力与自回归。验收：能够解释一条输入如何生成输出，以及模型为什么会出现幻觉。

## 1.2 模型能力与边界

文本、多模态、推理模型、MoE 基础、上下文窗口、输出限制、成本和延迟。实践：使用同一问题比较模型能力，记录输入输出 Token 和响应时间。

## 1.3 API 与消息协议

角色、消息、内容块、流式事件、停止条件、取消、异常。实践：实现最小 CLI 聊天，逐步支持多轮消息与流式输出。

## 1.4 Prompt Engineering

目标、约束、指令层次、Few-shot、提示注入基础。实践：用行程信息提取实验比较不同提示词。

## 1.5 Structured Output 与 Function Calling

JSON Schema、结构化输出和工具请求的区别，类型校验、错误及修复策略。实践：输出可验证的旅行计划或任务参数；错误参数不得被直接执行。

## 1.6 Model Gateway

统一模型契约、provider 适配、能力探测、模型路由与降级、Token 与成本统计。实践：实现至少两个模型适配器和一个可替换的模拟 provider；验证失败切换与预算限制。

**阶段验收：** 自研模型 SDK 可切换 provider、支持流式、解析并校验结构化输出及工具调用；错误、限流、超时和计量具有可重复测试。不要求自行训练大模型。

# 阶段二｜通用 Agent 核心

**目标：** 在同一工程中逐步构建不依赖特定业务的 Agent 内核。

## 2.1 Agent 定义与架构

比较 Chatbot、Workflow、Agent、Harness；认识目标、模型、工具、环境、状态及反馈。实践：对比固定流程与工具驱动的 Agent。

## 2.2 Agent Loop

感知、决策、行动、观察、反馈及终止；ReAct、计划与验证，最大步数和退出条件。实践：实现 Agent Loop，用模拟旅行助手检索天气并调整计划；验证终止与失败条件。

## 2.3 Tool System

注册、描述、Schema、发现、动态加载、参数校验、调用、并行、超时重试与副作用控制。实践：接入本地查询工具，验证无效参数被拒绝及重复调用的安全边界。

## 2.4 MCP Client / Host

协议架构、Tools/Resources/Prompts、能力协商、stdio 和 Streamable HTTP、认证与生命周期，理解客户端与宿主的边界。实践：接入独立 MCP Echo/查询工具（可复用 Rust MCP 学习成果）；验证发现、调用与失败处理。

## 2.5 Context Engineering

消息历史与实际模型输入、动态组装、预算、检索、裁剪、摘要、缓存、工具结果外置和重新检索。实践：用长文档和长工具结果比较压缩前后 Token 与回答质量。

## 2.6 Session & State

会话与运行状态、短期记忆、Checkpoint、状态机、历史分支、持久化与恢复。实践：中断进程后恢复同一任务，并验证新会话不继承旧会话的数据。

## 2.7 Memory

事实、偏好、经验、短期/长期记忆，更新、去重、冲突、来源、遗忘与访问边界。实践：保存并纠正一项测试偏好，再在新会话中检索；避免将未确认推断当作事实。

## 2.8 RAG

文档解析、分块、Embedding、向量与关键词检索、混合检索、重排、证据引用和无匹配处理。实践：构建小型知识库问答，验证回答引用正确来源。

## 2.9 Agent Skills

标准 SKILL.md、发现、相关性匹配、手动/按需调用、渐进式披露、依赖、组合和版本管理。实践：编写一个小型故障诊断 Skill，在需求不充分时先追问，再选择工具。

## 2.10 Human-in-the-Loop

澄清、补充信息、审批、暂停/恢复、途中纠正、拒绝与安全退出。实践：模拟审批问题，缺少业务编号和环境时零工具调用，确认后查询；超时报无证据，不虚构原因。

**阶段验收：** 通过一个独立的通用 Agent 入口验证多轮会话、工具调用和编排、MCP、上下文预算、知识检索、Skill 按需加载、跨会话记忆及安全审批。不同能力不能只靠孤立 Demo，需逐步并入同一个内核。

# 阶段三｜Agent Framework 与生产可用能力

**目标：** 保留通用内核，将其扩展为模块化、可部署、可运行、可维护的 Agent 工具。

## 3.1 Harness 架构

明确 Agent、Runner、Provider、Toolkit、Runtime、Backend 的接口与职责；区分业务逻辑、编排、模型适配和执行。实践：从阶段二提取可替换的组件，建立架构图和接口测试。

## 3.2 执行环境

文件读写、搜索、Shell、代码执行、工作区与沙箱。实践：在独立云端测试目录实现操作工具，拒绝越权文件读取和危险执行；验证权限隔离。

## 3.3 高阶任务规划

任务分解、依赖、DAG、状态机、工作流、反思及结果验证。实践：将调查、执行、验证整合为多步骤任务，测试每一步失败时的处理。

## 3.4 SubAgent / Multi-Agent

委派、并发、独立上下文、工具和权限隔离、结果汇总、协作与交接；了解 A2A 等跨 Agent 机制。实践：利用独立子任务完成研究与验证，确保父 Agent 能获取有依据的结果。

## 3.5 Durable Execution

后台任务、事件、队列、取消、中途干预、进度、断点恢复、幂等、限流与资源预算。实践：中途中断并恢复、模拟任务超时和重复事件，确认不重复执行有副作用的操作。

## 3.6 插件扩展

Middleware、Hooks、事件总线、配置、工具与 Skill 插件化、后端替换、扩展版本兼容。实践：添加独立日志、授权和工具执行中间件，不改变 Agent Loop 核心。

## 3.7 权限与安全

身份认证与授权、最小权限、执行隔离、凭证管理、用户审批、提示注入防御、租户/会话数据隔离、日志脱敏与审计。实践：用模拟恶意工具输出和越权请求验证执行层拦截。

## 3.8 自进化

经验提取、候选记忆和 Skill 生成、反馈、评测、人审、版本、回滚。实践：观察两次相似纠正，第三次使用预演验证候选 Skill，审核后再保存；不直接修改模型权重或自动提升权限。

## 3.9 可观测性与评测

Trace、日志、延迟、费用、任务级/工具级评测、固定测试数据、回归测试、故障注入。实践：基于可检查轨迹定位失败原因；比较成功率、错误率、重复执行及成本。

## 3.10 应用与部署

CLI、HTTP API、流式事件、配置管理、存储、依赖锁定、容器部署、健康检查与运行手册。实践：独立部署自研 Agent 工具，在新环境完成端到端的可重复验收。

**阶段验收：** 至少验证完成任务、主动追问、并行子任务、持久化恢复、中途取消、错误隔离、权限拒绝、凭证保护、事件追踪和端到端部署。生产可用范围以通过的测试和明确威胁模型为准，未验证的高可用、容量或多租户规模不得宣称已经具备。

# 教学方法与课程约定

- 每节按：实际问题 → 原理 → 图示（适用时）→ 设计与接口 → 学员亲自编码 → 正常和异常用例 → 小结与验收。

- 架构图、流程图、时序图、状态图和数据流图贯穿课程；图中的概念和组件应与源码和实验对应。

- 用生活场景或工作场景解释机制，不局限于单一例子；多节关联内容可以共享一个连续演进的实验。

- 由学员动手编写；不克隆后直接使用官方示例作为自己的实现。可参考源码及官方示例学习机制。

- 语气专业、可靠、专注；优先引用官方文档、规范、论文与公开源码；区分已验证事实、推测和设计建议。每阶段开始前深入核对相关材料，记录版本及学习依据，补足遗漏但不擅自改变总体路线。

- 核心知识必须沉淀为可用代码与测试。每阶段形成代码、可复现测试、关键设计决策和学习记录。未完成验收不得标记通过。

- 不采用未经验证的固定覆盖率百分比，不声称重现闭源产品内部。对于业务特化和模型训练、Agentic RL 或具身智能，前三阶段只讲必要理论，具体研究并非通用框架验收项。

# 初步参考资料地图

此处是已经初步核对的代表性资料，尚未逐章、逐文件全部分析。正式教学时按模块精确核对，查缺补漏，记录所依据的版本和链接。

- LLM：[Transformer 原始论文](https://arxiv.org/abs/1706.03762)、[OpenAI Token 说明](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)。

- 系统教程：[Hello Agents](https://github.com/datawhalechina/hello-agents)、[How Agentic](https://github.com/datawhalechina/how-agentic)、[微软 AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners)、[ReAct 论文](https://arxiv.org/abs/2210.03629)。

- Agent 工程原理：[Anthropic Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)、[Context Engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)、[Effective Harnesses](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)、[OpenAI Agent 指南](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)。

- 公开实现和机制：[Codex Agent Loop](https://openai.com/index/unrolling-the-codex-agent-loop/)、[Codex 源码](https://github.com/openai/codex)、[Claude Code 官方机制](https://code.claude.com/docs/en/how-claude-code-works)、[Pi](https://github.com/earendil-works/pi)、[Ling-Harness](https://github.com/inclusionAI/Ling-Harness)、[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)。

- 互操作：[MCP 规范](https://modelcontextprotocol.io/specification/2026-07-28/basic)、[Agent Skills](https://agentskills.io/)。

- 框架对照：[LangChain](https://docs.langchain.com/oss/python/langchain/overview)、[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)、[Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)。

- 工程验收：[OpenAI Agent 工作流评测](https://developers.openai.com/api/docs/guides/agent-evals)、[Agent Skills 评测](https://developers.openai.com/blog/eval-skills)。

# 当前学习进度

课程总纲已制定。下一步：1.1 LLM 原理。正式教学前先核对对应资料、拆分必要的小节和实验。尚未实施代码或运行验收。
