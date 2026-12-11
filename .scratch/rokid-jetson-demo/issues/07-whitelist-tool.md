# 07: 白名单管理工具

**What to build:** 辅助工具，帮助学校管理员准备白名单数据（CSV + 照片目录结构）。

**Blocked by:** 01

**Status:** ready-for-agent

- [ ] CSV 模板下载（children.csv / pickers.csv / relationships.csv）
- [ ] 照片目录组织工具：自动从文件名推断 ID
- [ ] FaceEmbedding 预提取：批量处理照片生成 `.bin` 文件
- [ ] 数据校验：检查 CSV 格式、缺失照片、重复 ID
- [ ] 验证：生成的白名单能被 Ticket 01 正确加载
