# 01: 白名单加载器

**What to build:** 读取 CSV 文件和照片目录，启动时批量提取所有人脸特征向量并缓存内存，提供基于特征向量的匹配查询接口。

**Blocked by:** 无，可立即开始

**Status:** ready-for-agent

- [ ] 支持 `children.csv`、`pickers.csv`、`relationships.csv` 三个 CSV 文件格式
- [ ] 支持配置照片目录路径（如 `data/photos/`）
- [ ] 启动时为每个白名单条目加载并提取 FaceEmbedding（使用 InsightFace）
- [ ] 提供查询接口：给定一个 FaceEmbedding，返回匹配的 Child 或 AuthorizedPicker 及其关联信息
- [ ] 单元测试：验证 CSV 解析正确、FaceEmbedding 提取成功、查询返回预期结果
