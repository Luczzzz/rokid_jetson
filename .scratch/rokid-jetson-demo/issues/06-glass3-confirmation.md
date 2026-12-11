# 06: Glass3 语音与触控确认

**What to build:** 警察通过语音命令或触控确认匹配结果，将 MatchRecord 写入日志。

**Blocked by:** 05

**Status:** ready-for-agent

- [ ] 语音识别：识别"确认"/"放行"命令（中文）
- [ ] 触控备选：眼镜腿触摸区域点击确认
- [ ] 触发 `MatchConfirmed` 事件，写入 MatchRecord（时间戳、人脸 ID、匹配类型、关联信息、确认方式）
- [ ] 日志文件：本地保存 `match_records.log`（JSONL 格式）
- [ ] 验证：说"确认"后，日志文件记录正确
