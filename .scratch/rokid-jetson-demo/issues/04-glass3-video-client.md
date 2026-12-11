# 04: Glass3 视频采集与 gRPC 客户端

**What to build:** Glass3 端采集摄像头帧，通过 WiFi 发给 Jetson gRPC 服务，接收 MatchResult。

**Blocked by:** 03

**Status:** ready-for-agent

- [ ] 实现 Glass3 视频采集（Rokid SDK 或 Android CameraX）
- [ ] JPEG 帧编码（质量 80%）
- [ ] gRPC 客户端连接 Jetson（Jetson 建 WiFi 热点，Glass3 连接）
- [ ] 持续发送帧流，接收 MatchResult
- [ ] 验证：Glass3 能稳定传输视频到 Jetson，控制台打印 MatchResult
