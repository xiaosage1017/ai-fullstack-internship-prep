# RAG Agent 学习练习

这里记录从模型调用、Few-shot 提示工程到 RAG 检索基础的 Python 练习。

- `02OpenAI库基础使用/`：普通调用、流式输出和历史消息
- `03提示词工程_FewShot/`：金融文本分类、匹配、字段抽取和 JSON
- `04RAG_LangChain/`：NumPy 余弦相似度；目前不含完整的 LangChain 问答链路
- [学习日报](daily_md/2026-12-26.md) · [学习者画像](user_profile.md)

## 运行说明

安装依赖：`python -m pip install openai numpy`。JSON 基础练习仅使用标准库；余弦相似度练习不访问模型服务。

远端模型示例读取 `OPENAI_API_KEY`。使用专属部署的示例已改为读取 `OPENAI_BASE_URL`；未设置时默认使用 DashScope 兼容端点。请确认所选服务支持脚本里的模型名称。文本匹配练习使用本地兼容端点 `http://localhost:11434/v1`，需自行启动并准备脚本指定的模型。请勿把密钥写入源码或提交 `.env`。
