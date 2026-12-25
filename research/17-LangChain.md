# 17｜LangChain · 中间件的嵌套与返回顺序

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　3.1 3.6　 **核查方式**　静态追踪　 **日期**　2026-12-25

## 执行路径

表面上的中间件列表会组成嵌套调用。第一项包裹其余项，空列表与单处理器有单独的简化路径。进入顺序影响参数检查发生的位置。

```mermaid
flowchart TD
  N0["create_agent"]
  N1["组合处理器"]
  N0 --> N1
  N2["外层进入"]
  N1 --> N2
  N3["内层调用"]
  N2 --> N3
  N4["返回命令"]
  N3 --> N4
  N5["外层退出"]
  N4 --> N5

```

## 状态与失败边界

模型调用返回的命令按内层先、外层后的次序累计，不能简单用字典覆盖。异步实现还要保证取消时清理上下文。这个发现针对模型调用包装器，不自动适用于所有工具 Hook。

## 测试证据与局限

上游 composition 测试检查空列表、单项、双处理器及命令组合。未运行 LangChain，发布记录按仓库组件区分。

## 自研实验与验收

实现日志与参数转换两个中间件，记录进入与退出顺序，验证正常、短路、异常三条路径。最终授权放在所有输入改写之后，清理逻辑在异常时也运行。

## 核对入口

- [langchain-ai/langchain · 3e218566f2](https://github.com/langchain-ai/langchain/tree/3e218566f2d6b0534ae47c30f834e23b57a4c545) · [发行记录 langchain-core==1.9.6](https://github.com/langchain-ai/langchain/releases/tag/langchain-core%3D%3D1.9.6)

`libs/langchain_v1/langchain/agents/factory.py`　[factory.py L295](https://github.com/langchain-ai/langchain/blob/3e218566f2d6b0534ae47c30f834e23b57a4c545/libs/langchain_v1/langchain/agents/factory.py#L295) · [factory.py L387](https://github.com/langchain-ai/langchain/blob/3e218566f2d6b0534ae47c30f834e23b57a4c545/libs/langchain_v1/langchain/agents/factory.py#L387) · [factory.py L838](https://github.com/langchain-ai/langchain/blob/3e218566f2d6b0534ae47c30f834e23b57a4c545/libs/langchain_v1/langchain/agents/factory.py#L838)

`libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py`　[test_composition.py L43](https://github.com/langchain-ai/langchain/blob/3e218566f2d6b0534ae47c30f834e23b57a4c545/libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py#L43) · [test_composition.py L48](https://github.com/langchain-ai/langchain/blob/3e218566f2d6b0534ae47c30f834e23b57a4c545/libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py#L48) · [test_composition.py L61](https://github.com/langchain-ai/langchain/blob/3e218566f2d6b0534ae47c30f834e23b57a4c545/libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py#L61) · [test_composition.py L96](https://github.com/langchain-ai/langchain/blob/3e218566f2d6b0534ae47c30f834e23b57a4c545/libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py#L96)
