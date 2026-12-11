# 03: Jetson gRPC 服务

**What to build:** 定义 gRPC proto，将匹配核心封装为服务，在 Jetson 上运行，接收视频帧并返回 MatchResult。

**Blocked by:** 02

**Status:** ready-for-agent

- [ ] 定义 proto（VideoFrame → MatchResult）
- [ ] 封装 Ticket 02 的匹配核心为 gRPC 方法
- [ ] 在 Jetson 上启动 gRPC 服务（监听 0.0.0.0:50051）
- [ ] 支持多帧并发请求
- [ ] 验证：用 `grpcurl` 传入测试照片，返回预期 MatchResult
