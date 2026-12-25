# 04｜Codex · 回合、压缩与工具授权

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　2.5 2.11 3.2 3.7 3.13　 **核查方式**　静态追踪　 **日期**　2026-12-25

## 执行路径

回合入口先根据配置与能力决定是否压缩，采样路径和压缩历史重建分属不同模块。压缩替换的是下一次模型可见的历史，任务权限和工作区事实需要独立维护。

```mermaid
flowchart TD
  N0["run_turn"]
  N1["采样前预算检查"]
  N0 --> N1
  N2["模型采样"]
  N1 --> N2
  N3["工具路由"]
  N2 --> N3
  N4["注册表与策略"]
  N3 --> N4
  N5["受控执行"]
  N4 --> N5

```

## 状态与失败边界

路由器分派调用，注册表处理工具相关的前置 Hook。需要沙箱的工具还会进入执行编排。参数可能被 Hook 改写，若审批缓存只看原始请求就会把旧批准用于新动作。并非所有工具都走同一沙箱分支。

## 测试证据与局限

registry_tests 中 hook_updates_use_validated_payload_bytes_for_freshness 检查改写后的有效载荷。对照工具路由与编排源码，未编译 Rust 客户端。

## 自研实验与验收

将模型请求、实际调用和授权决定分别记入轨迹。批准写入 A 后由测试钩子改成 B，执行前必须重新核对。压缩后重复该用例，旧批准依然不得复用。

## 核对入口

- [openai/codex · f8cc658d46](https://github.com/openai/codex/tree/f8cc658d4616a071489aa0d2d67a04b57cb20412) · [发行记录 rust-v0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0)

`codex-rs/core/src/session/turn.rs`　[turn.rs L297](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/session/turn.rs#L297) · [turn.rs L354](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/session/turn.rs#L354) · [turn.rs L834](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/session/turn.rs#L834) · [turn.rs L2197](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/session/turn.rs#L2197)

`codex-rs/core/src/compact.rs`　[compact.rs L99](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/compact.rs#L99)

`codex-rs/core/src/tools/router.rs`　[router.rs L442](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/tools/router.rs#L442)

`codex-rs/core/src/tools/registry.rs`　[registry.rs L806](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/tools/registry.rs#L806) · [registry.rs L955](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/tools/registry.rs#L955)

`codex-rs/core/src/tools/orchestrator.rs`　[orchestrator.rs L113](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/tools/orchestrator.rs#L113)

`codex-rs/core/src/tools/registry_tests.rs`　[registry_tests.rs L626](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/tools/registry_tests.rs#L626)

`codex-rs/core/src/agents_md.rs`　[agents_md.rs L68](https://github.com/openai/codex/blob/f8cc658d4616a071489aa0d2d67a04b57cb20412/codex-rs/core/src/agents_md.rs#L68)
