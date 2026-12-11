# 02: 人脸检测与匹配核心

**What to build:** 给定一帧 JPEG 图像，检测人脸、提取 FaceEmbedding、查白名单，返回 MatchResult 及关联信息。

**Blocked by:** 01

**Status:** ready-for-agent

- [ ] 使用 InsightFace + TensorRT 在 Jetson 上运行
- [ ] 输入：JPEG 帧；输出：MatchResult 结构（type: CHILD_MATCHED | PICKER_MATCHED | NO_MATCH | MANUAL_CHECK_REQUIRED，person_info，related_info，score）
- [ ] 人脸检测：检测图像中所有人脸，过滤置信度过低的
- [ ] 特征提取：对每个检测到的人脸提取 FaceEmbedding
- [ ] 白名单匹配：遍历白名单，计算相似度，返回最高分匹配
- [ ] 阈值配置：可配置匹配阈值（默认 0.6，对应 1-5% 误识率）
- [ ] 单元测试：用测试照片验证匹配逻辑正确
