# 08｜Agent-Skills · 技能目录与按需加载

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　2.9 2.11 3.6　 **核查方式**　参考库测试　 **日期**　2026-12-25

## 执行路径

格式规范和参考库覆盖元数据与资源组织。解析器把前言和正文分离，校验器检查必需字段、目录名称等约束，候选清单要正确转义特殊字符。

```mermaid
flowchart TD
  N0["目录定位"]
  N1["解析元数据"]
  N0 --> N1
  N2["校验"]
  N1 --> N2
  N3["生成候选描述"]
  N2 --> N3
  N4["宿主决定加载与授权"]
  N3 --> N4

```

## 状态与失败边界

按需提供描述、正文、引用文件可以节省输入预算。宿主另行决定匹配、优先级、版本冲突和脚本执行范围。通过格式校验没有授予执行能力。

## 测试证据与局限

实跑固定提交 skills-ref 的 parser、validator 和 prompt 测试，40 项通过。包含目录名不一致、描述格式和特殊字符转义。未衡量模型自动匹配准确率。

## 自研实验与验收

用两份近义技能跑正例、负例和冲突例。分别记候选命中、实际加载、资源访问和执行授权。禁用脚本权限后仍能读取允许的说明，脚本调用次数为零。

## 核对入口

- [agentskills/agentskills · 83021e2be4](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e)

`skills-ref/src/skills_ref/parser.py`　[parser.py L12](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/parser.py#L12) · [parser.py L30](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/parser.py#L30) · [parser.py L67](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/parser.py#L67)

`skills-ref/src/skills_ref/validator.py`　[validator.py L118](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/validator.py#L118) · [validator.py L150](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/validator.py#L150)

`skills-ref/tests/test_validator.py`　[test_validator.py L107](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/tests/test_validator.py#L107)

`skills-ref/tests/test_prompt.py`　[test_prompt.py L55](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/tests/test_prompt.py#L55)

`docs/specification.mdx`　[specification.mdx L216](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/specification.mdx#L216)
