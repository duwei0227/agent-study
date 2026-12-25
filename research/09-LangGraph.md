# 09｜LangGraph · 中断恢复与节点重入

[研究索引](README.md) · [跨框架对照](14-跨框架架构对比.md) · [课程映射](15-知识点与课程映射.md) · [实验记录](lab/README.md)

**对应主课**　2.6 2.10 3.3 3.5　 **核查方式**　上游选测与节点实验　 **日期**　2026-12-25

## 执行路径

一次图执行的状态由节点读写和调度边界共同决定。检查点保存图进度，待提交写入可以帮助恢复已完成分支。中断保存了恢复所需信息，Python 函数栈不会被完整冻结。

```mermaid
flowchart TD
  N0["tick"]
  N1["调度节点"]
  N0 --> N1
  N2["保存写入"]
  N1 --> N2
  N3["interrupt"]
  N2 --> N3
  N4["记录待答项"]
  N3 --> N4
  N5["Command 恢复"]
  N4 --> N5

```

## 状态与失败边界

恢复节点再次执行到 interrupt 时才取到回答。若之前做了非幂等写入，它可能重做。并发等待时用中断标识定位，严格恢复策略下未知标识和已经回答的标识有独立错误路径。

## 测试证据与局限

langgraph 1.3.6 上两组上游用例共 30 项通过，夹具为内存存储和同步持久化设置。本地探针观察到 entered、entered、returned。没有验证进程崩溃后的磁盘持久性。

## 自研实验与验收

拆开准备、等待与提交三个节点。把写入挪到批准后仍要解决回执丢失。以稳定操作标识查证，无法判断时停止。分别检查恢复次数、请求次数、实际生效次数。

## 核对入口

- [langchain-ai/langgraph · 2d0dc8c66c](https://github.com/langchain-ai/langgraph/tree/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26) · [发行记录 1.3.6](https://github.com/langchain-ai/langgraph/releases/tag/1.3.6)

`libs/langgraph/langgraph/pregel/_loop.py`　[_loop.py L492](https://github.com/langchain-ai/langgraph/blob/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26/libs/langgraph/langgraph/pregel/_loop.py#L492) · [_loop.py L588](https://github.com/langchain-ai/langgraph/blob/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26/libs/langgraph/langgraph/pregel/_loop.py#L588) · [_loop.py L679](https://github.com/langchain-ai/langgraph/blob/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26/libs/langgraph/langgraph/pregel/_loop.py#L679) · [_loop.py L875](https://github.com/langchain-ai/langgraph/blob/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26/libs/langgraph/langgraph/pregel/_loop.py#L875) · [_loop.py L957](https://github.com/langchain-ai/langgraph/blob/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26/libs/langgraph/langgraph/pregel/_loop.py#L957)

`libs/langgraph/langgraph/types.py`　[types.py L976](https://github.com/langchain-ai/langgraph/blob/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26/libs/langgraph/langgraph/types.py#L976)

`libs/langgraph/tests/test_interruption.py`　[test_interruption.py L186](https://github.com/langchain-ai/langgraph/blob/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26/libs/langgraph/tests/test_interruption.py#L186)

`libs/langgraph/tests/test_strict_resume.py`　[test_strict_resume.py L90](https://github.com/langchain-ai/langgraph/blob/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26/libs/langgraph/tests/test_strict_resume.py#L90) · [test_strict_resume.py L126](https://github.com/langchain-ai/langgraph/blob/2d0dc8c66c5b11e74e58dbe7fa01a09b28158d26/libs/langgraph/tests/test_strict_resume.py#L126)
