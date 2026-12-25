# 10｜Deep-Agents · 子任务继承与回传

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　2.5 3.1 3.4 3.6　 **核查方式**　静态追踪　 **日期**　2026-12-25

## 执行路径

组装阶段安装子任务中间件，调用阶段按子任务类型选取执行对象。普通委派、共享图结构的声明式分叉、外部编译子图有不同的继承规则。

```mermaid
flowchart TD
  N0["create_deep_agent"]
  N1["SubAgentMiddleware"]
  N0 --> N1
  N2["选择子图"]
  N1 --> N2
  N3["准备状态"]
  N2 --> N3
  N4["调用"]
  N3 --> N4
  N5["返回更新"]
  N4 --> N5

```

## 状态与失败边界

声明式分叉能继承同构图的部分内部通道。对不透明的编译子图则过滤私有键，普通委派也单独构造输入。返回 Command 更新父状态时再次选取允许回传的字段。复制历史与暴露权限必须分开决定。

## 测试证据与局限

上游测试检查父到子、兄弟之间的私有状态传播。对照源码中的分叉例外，不能把普通子任务的测试结论推广到所有分叉。未运行 Deep Agents。

## 自研实验与验收

给父子各放一份同名私有标记，分别跑独立委派和上下文分叉，检查子输入及回传。自研实现默认按字段允许列表投影，并单独限制子任务工具和预算。

## 核对入口

- [langchain-ai/deepagents · 7c12a665f8](https://github.com/langchain-ai/deepagents/tree/7c12a665f828902543de7ef9ee2bbc26dc5398f0) · [发行记录 deepagents==0.7.56](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.56)

`libs/deepagents/deepagents/graph.py`　[graph.py L330](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/deepagents/graph.py#L330) · [graph.py L1034](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/deepagents/graph.py#L1034)

`libs/deepagents/deepagents/middleware/subagents.py`　[subagents.py L845](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/deepagents/middleware/subagents.py#L845) · [subagents.py L912](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/deepagents/middleware/subagents.py#L912) · [subagents.py L927](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/deepagents/middleware/subagents.py#L927) · [subagents.py L932](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/deepagents/middleware/subagents.py#L932) · [subagents.py L943](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/deepagents/middleware/subagents.py#L943) · [subagents.py L988](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/deepagents/middleware/subagents.py#L988)

`libs/deepagents/tests/unit_tests/test_subagents.py`　[test_subagents.py L440](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/tests/unit_tests/test_subagents.py#L440) · [test_subagents.py L523](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/tests/unit_tests/test_subagents.py#L523)

`libs/deepagents/deepagents/middleware/filesystem.py`　[filesystem.py L4007](https://github.com/langchain-ai/deepagents/blob/7c12a665f828902543de7ef9ee2bbc26dc5398f0/libs/deepagents/deepagents/middleware/filesystem.py#L4007)
