# 16｜DeepSeek-Harness · 插件组合与每步工具选择

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　2.2 2.3 3.1 3.6 3.9　 **核查方式**　预览源码与独立对照　 **日期**　2026-12-25

## 执行路径

官方仓库将 dsh 标为开发者预览，采用 Cordis 插件。Agent Loop 在 preStep 选择模型、捕获 ToolStep 并组装系统提示，随后执行前置钩子。请求阶段检查已选模型和推理配置，减少提示按一套模型准备、实际请求却换成另一套的风险。

```mermaid
flowchart TD
  N0["收取消息"]
  N1["preStep"]
  N0 --> N1
  N2["固定模型与工具视图"]
  N1 --> N2
  N3["请求钩子"]
  N2 --> N3
  N4["流式尝试"]
  N3 --> N4
  N5["消息提交"]
  N4 --> N5
  N6["工具调度"]
  N5 --> N6

```

## 状态与失败边界

区分步内用于声明的工具视图与实际分派所选择的根注册表。工具列表顺序有专门测试，注册顺序不能默默改变请求。请求完成钩子可决定重试，成功的助手消息通过 live.settle 与会话追加关联，之后才处理工具调用。

## 测试证据与局限

静态核对工具顺序、持久化失败、根执行器切换与卸载测试。未安装、未加载第三方插件、未运行 dsh。README 与 SAFETY 明确预览及隔离局限，只吸收可移植的设计问题。

## 自研实验与验收

自研最小插件宿主。反转注册顺序后请求工具列表保持稳定。在展示与执行之间撤销工具，执行器拒绝。让写入会话失败，界面撤回未确认的完成状态。预览 API 不进入主课代码。

## 逐步跟踪一次工具调用

| 时刻 | 读写对象 | 应检查的事实 |
|---|---|---|
| preStep | 消息收件箱、模型选择、ToolStep、系统提示 | 进入本步时模型看到哪些工具，选择与提示是否一致 |
| request | 已准备的模型、参数、可重试尝试 | 参数改写能否改变本步已选的模型，重试有无独立记录 |
| request-finish | 流式帧、尝试编号、结束原因 | 本次应重试、放弃还是结算 |
| settle | 会话追加结果和序号 | 临时展示是否对应一条成功保存的消息 |
| dispatch | 当前作用域、根执行器与工具管线 | 调用方声明的工具在执行时是否仍可用 |

**设计取舍**　冻结每步声明有助于重放，却无法替代执行时权限检查。动态根注册表支持插件卸载，也会让正在准备的调用与后续请求面对不同的可见集合。自研阶段先用不可变目录快照、分派前重查和会话提交三个接口验证，再决定是否需要完整的插件容器。

本地 Host 用例只验证名称撤销与提交失败。相同名称换成不同实现、已开始的批次被卸载以及异步取消仍需单独测试。课程要求绑定实现版本，禁止使用同名替换绕过批准。

## 核对入口

- [deepseek-ai/deepseek-harness · e018ed8b99](https://github.com/deepseek-ai/deepseek-harness/tree/e018ed8b99eca2bef24dcd5299146e4e9ab002c4)

`README.md`　[README.md L9](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/README.md#L9)

`SAFETY.md`　[SAFETY.md L7](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/SAFETY.md#L7)

`packages/core/agent-loop/src/agent.ts`　[agent.ts L291](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/src/agent.ts#L291) · [agent.ts L303](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/src/agent.ts#L303) · [agent.ts L428](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/src/agent.ts#L428) · [agent.ts L496](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/src/agent.ts#L496) · [agent.ts L555](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/src/agent.ts#L555) · [agent.ts L577](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/src/agent.ts#L577) · [agent.ts L596](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/src/agent.ts#L596) · [agent.ts L634](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/src/agent.ts#L634)

`packages/core/tool-registry-native/src/index.ts`　[index.ts L11](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/tool-registry-native/src/index.ts#L11)

`packages/core/tools/src/pipeline.ts`　[pipeline.ts L416](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/tools/src/pipeline.ts#L416)

`packages/core/agent-loop/tests/tool-order.spec.ts`　[tool-order.spec.ts L85](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/tests/tool-order.spec.ts#L85)

`packages/core/agent-loop/tests/loop.spec.ts`　[loop.spec.ts L162](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/tests/loop.spec.ts#L162)

`packages/core/agent-loop/tests/tool-executors.spec.ts`　[tool-executors.spec.ts L129](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/agent-loop/tests/tool-executors.spec.ts#L129)

`packages/core/tools/tests/registry-composition.spec.ts`　[registry-composition.spec.ts L101](https://github.com/deepseek-ai/deepseek-harness/blob/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/packages/core/tools/tests/registry-composition.spec.ts#L101)
