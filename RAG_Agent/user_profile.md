# 学习者画像

**当前阶段：** 零基础入门

## 当前技能

以下来自 Python 注释和对应的[代码练习记录](daily_md/2026-12-26.md)，不代表已验证能独立完成。

- **模型调用：** 创建 OpenAI SDK 客户端，发送消息、传入历史对话并读取回复。
- **流式输出：** 逐块读取回复，用 `end` 控制分隔、用 `flush=True` 立即刷新输出。
- **Few-shot 提示词：** 准备输入和答案示例，用于文本分类、文本匹配和字段抽取。
- **JSON：** 用 `json.dumps` 和 `json.loads` 在 Python 数据与 JSON 字符串之间转换。
- **余弦相似度：** 用 NumPy 比较两个已有向量的相似度。
- **LangChain 基础调用：** 用 `ChatOpenAI.invoke()` 获取完整回复，从 `AIMessage.content` 读取正文。
