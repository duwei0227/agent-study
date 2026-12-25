# 研究实验记录

[研究索引](../README.md) · [跨框架对照](../14-跨框架架构对比.md)

2026-12-25 UTC，Linux，CPython 3.12.14。独立环境用于研究，不进入课程工程。无需模型密钥。下载依赖与上游测试需要联网。本地对照使用模拟传输、内存检查点和纯 Python 逻辑。

## 复现

在仓库根目录执行。建议使用不含凭证的独立测试环境。运行前可检查 [依赖版本](requirements.txt)、[上游输入及 SHA-256](inputs.json)、[测试选择与下载逻辑](replay.py) 和 [夹具](fixtures.py)。

```bash
uv venv --python 3.12 .venv-research
uv pip install --python .venv-research/bin/python -r research/lab/requirements.txt
.venv-research/bin/python -B -m pytest -p no:cacheprovider -q -o asyncio_default_fixture_loop_scope=function research/lab/test_contracts.py
.venv-research/bin/python research/lab/replay.py
```

replay.py 仅下载清单内的公开文件，检查摘要后在临时目录运行 pytest。源码入口不可用时尝试同一文件的 GitHub blob。脚本不提供操作系统级沙箱。未完整复制上游 CI 的插件、存储后端和平台组合。

| 默认上游组 | 版本或来源 | 实测结果 | 实际范围 |
|---|---|---|---|
| Agent Skills | [固定提交](../08-Agent-Skills.md) | 40 通过 | parser、validator、prompt |
| LangGraph | 1.3.6 | 13 + 17 通过 | interruption、strict_resume。内存检查点、asyncio、sync 持久化参数 |
| Claude Agent SDK | 0.2.205 | 4 通过 | 权限回调，不启动 CLI |
| MCP | 2.4.1 | 4 通过，90 未选 | 元数据与发现版本协商 |
| A2A Python | 1.4.1 与配套标签 | 20 通过 | TaskManager。使用 asyncio 自动模式，依赖产生一项遥测弃用警告 |

默认上游组合计 **98 通过**。除 A2A 配套标签外，测试源为核查时的固定仓库快照，不能假定快照和已安装发行版源码完全相同。未对未选测试做通过推断。

## 本地对照

[六项测试](test_contracts.py) 均通过。两项用真实 SDK 组装请求并由 MockTransport 返回 400，分别验证 URL、角色字段和回执 ID。最初为两端都提供 /v1/，Claude 产生重复前缀，现已分开配置。第三项在 LangGraph 中恢复一次节点，观察进入两次、完成一次。第四项用事件强制第二个任务先完成，验证完成顺序和返回顺序可分离。最后两项用独立的教学 Host 检查目录排序、撤权和提交失败。后面三项未执行 Pi 或 DeepSeek 的产品代码。

## 单独复现版本差异

```bash
.venv-research/bin/python research/lab/replay.py --compare-main
```

上述命令先重跑默认组，再跑 [A2A 固定主分支测试](../13-A2A.md)。预期最后一步非零退出，不能用它替代正常回归。末组 20 通过、2 失败，失败为 test_append_preserves_artifact_extensions 的 initial0、initial1。已有 20 项与默认组重叠，不能重复计数。已核对发行包实现与 v1.4.1 对应文件一致，主分支在追加产物时新增扩展合并逻辑。首轮未启用异步插件造成的执行错误已通过配置解决，不计入这两项行为差异。
