# GLOSSARY.md

## 核心术语

### 护学岗 (School Safety Post)
公安干警在校园门口设立的固定值守岗位，负责保护学生上下学期间的安全。
**避免使用**: "巡逻岗"（本项目为固定岗，非移动巡逻）

### 小朋友 (Child)
白名单中登记的在校学龄儿童。系统识别到其人脸时，显示其基本信息与对应授权接送人列表。
**避免使用**: "学生"（强调被保护身份，非学籍概念）

### 接送人 / 授权接送人 (AuthorizedPicker)
白名单中明确授权可接送某小朋友的人员，由学校预先录入。系统识别到其人脸时，显示其信息与对应小朋友信息。Demo 阶段不区分是否为法定监护人。
**避免使用**: "监护人"（Demo 阶段不做法律角色区分）

### 白名单 (Whitelist)
系统预置的授权数据集，包含：小朋友列表、接送人列表、以及两者之间的授权关系。同一张人脸只能属于一类（Child 或 AuthorizedPicker，不交叉）。Demo 阶段通过手动上传（CSV/JSON）导入，不接入外部系统。
**避免使用**: "数据库"、"库"（Demo 下是本地文件/内存）

### 人脸特征向量 (FaceEmbedding)
由人脸识别模型从人脸图片中提取的高维向量，用于比对识别。原始图片不持久化存储，只存向量。

### 匹配得分 (MatchScore)
两个 FaceEmbedding 之间的相似度，范围 0–1。高于阈值视为候选匹配，仍需人工确认。

### 匹配记录 (MatchRecord)
一次完整识别+匹配过程的记录，包含：识别到的人脸、匹配类型（Child 还是 AuthorizedPicker）、匹配结果、MatchScore、时间戳、处理结果（确认/人工核对）。

### 匹配类型 (MatchType)
一次识别的结果分类：`CHILD_MATCHED`（识别到小朋友）、`PICKER_MATCHED`（识别到接送人）、`NO_MATCH`（白名单无此人）。

## 领域事件

### FaceDetected
摄像头画面中检测到人脸，提取 FaceEmbedding，触发白名单查询。

### ChildMatched
FaceEmbedding 命中白名单中的小朋友，系统显示该小朋友信息及其对应授权接送人列表。

### PickerMatched
FaceEmbedding 命中白名单中的接送人，系统显示该接送人信息及其对应小朋友信息。

### NoMatch
FaceEmbedding 与白名单中所有条目的 MatchScore 均低于阈值。

### ManualCheckRequired
识别置信度过低，系统提示警察人工核对。

### MatchConfirmed
警察通过眼镜端（语音/触控）确认本次匹配正确，记录到 MatchRecord。
