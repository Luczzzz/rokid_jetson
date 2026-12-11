# 05: Glass3 AR 显示

**What to build:** 将 MatchResult 渲染为 AR overlay，显示在 Rokid Glass3 上。

**Blocked by:** 04

**Status:** ready-for-agent

- [ ] 接收 MatchResult，根据 type 显示不同状态：
  - `CHILD_MATCHED`: 绿色 ✓ + 小朋友姓名/班级 + "接送人: XXX"
  - `PICKER_MATCHED`: 绿色 ✓ + 接送人姓名 + "小朋友: XXX"
  - `NO_MATCH`: 黄色 ⚠️ + "未知人员"
  - `MANUAL_CHECK_REQUIRED`: 黄色 ⚠️ + "请核对身份"
- [ ] 在摄像头画面右上角显示匹配框（绿色/黄色边框）
- [ ] 文字清晰可读（大字体、高对比度）
- [ ] 验证：警察佩戴眼镜看到 AR 叠加信息
