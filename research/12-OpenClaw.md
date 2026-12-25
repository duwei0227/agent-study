# 12｜OpenClaw · 主动任务的触发与投递

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　3.5 3.7 3.15　 **核查方式**　静态追踪　 **日期**　2026-12-25

## 执行路径

调度定义描述周期，occurrence 表示某次具体到期。进入执行前先核对所有者和本次准入信息。条件求值本身也可能消耗资源，所以准入先于条件逻辑。

```mermaid
flowchart TD
  N0["计划到期"]
  N1["核对所有者"]
  N0 --> N1
  N2["触发实例准入"]
  N1 --> N2
  N3["暂停检查"]
  N2 --> N3
  N4["条件评估"]
  N3 --> N4
  N5["执行与投递"]
  N4 --> N5

```

## 状态与失败边界

父任务暂停时存在返回 skipped 的分支，并明确 executionStarted 与 deliveryAttempted。命令类型有单独路径，不能把一类载荷的分支推广到全部。未开始、执行失败、已执行但投递失败需要三种恢复策略。

## 测试证据与局限

上游 occurrence 测试覆盖准入顺序和无准入器的路径。仓库树返回结果有截断，只核对已取到的定时模块，未对整个 Gateway 或记忆系统下结论。

## 自研实验与验收

设计四个标识区分计划、触发、尝试、投递。模拟重复触发、授权撤销和通知超时，记录条件求值、任务写入、通知各自次数。投递失败时复用已验证成果。

## 核对入口

- [openclaw/openclaw · 757a9defba](https://github.com/openclaw/openclaw/tree/757a9defba16ad67e79f78d1a1691714ffce5f90) · [发行记录 v2026.12.20](https://github.com/openclaw/openclaw/releases/tag/v2026.12.20)

`src/cron/service/timer-execution.ts`　[timer-execution.ts L48](https://github.com/openclaw/openclaw/blob/757a9defba16ad67e79f78d1a1691714ffce5f90/src/cron/service/timer-execution.ts#L48) · [timer-execution.ts L280](https://github.com/openclaw/openclaw/blob/757a9defba16ad67e79f78d1a1691714ffce5f90/src/cron/service/timer-execution.ts#L280) · [timer-execution.ts L298](https://github.com/openclaw/openclaw/blob/757a9defba16ad67e79f78d1a1691714ffce5f90/src/cron/service/timer-execution.ts#L298) · [timer-execution.ts L304](https://github.com/openclaw/openclaw/blob/757a9defba16ad67e79f78d1a1691714ffce5f90/src/cron/service/timer-execution.ts#L304)

`src/cron/service/occurrence-admission.ts`　[occurrence-admission.ts L9](https://github.com/openclaw/openclaw/blob/757a9defba16ad67e79f78d1a1691714ffce5f90/src/cron/service/occurrence-admission.ts#L9) · [occurrence-admission.ts L25](https://github.com/openclaw/openclaw/blob/757a9defba16ad67e79f78d1a1691714ffce5f90/src/cron/service/occurrence-admission.ts#L25)

`src/cron/service/timer-execution.occurrence.test.ts`　[timer-execution.occurrence.test.ts L151](https://github.com/openclaw/openclaw/blob/757a9defba16ad67e79f78d1a1691714ffce5f90/src/cron/service/timer-execution.occurrence.test.ts#L151) · [timer-execution.occurrence.test.ts L166](https://github.com/openclaw/openclaw/blob/757a9defba16ad67e79f78d1a1691714ffce5f90/src/cron/service/timer-execution.occurrence.test.ts#L166) · [timer-execution.occurrence.test.ts L215](https://github.com/openclaw/openclaw/blob/757a9defba16ad67e79f78d1a1691714ffce5f90/src/cron/service/timer-execution.occurrence.test.ts#L215)
