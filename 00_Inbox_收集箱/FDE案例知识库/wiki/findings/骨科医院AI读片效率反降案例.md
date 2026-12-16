---
type: finding
title: 骨科医院 AI 读片：技术可行但医生复核反降效率
source: "[[sources/16-datawhale-fde实战营--32-datawhale-fde实战营第四课什么样的-ai-场景值得做--17k8d1u]]"
confidence: medium
replicated: null
tags: [案例, 医疗, AI读片, 验证]
related: [Jean, AI场景评估四标准, 咨询做what-why技术做how, 旅行社AI场景分化案例]
created: 2026-09-16
updated: 2026-09-16
sources: ["Datawhale FDE实战营/Datawhale FDE实战营第四课：什么样的 AI 场景值得做？ .md"]
---

# 骨科医院 AI 读片：技术可行但医生复核反降效率

## 背景

[[entities/Jean]] 的骨科医院客户：医院场景复杂——数据不能上云、需本地部署；骨科大量场景需要拍片子。最初设想：用 AI 视觉识别能力做片子审查与诊断，减少医生工作量。

## 结果

做了小规模尝试后发现：**医生在复核 AI 产出的报告时，反而需要花很长很长的时间**——该场景技术上可实现，但在医院实际经营中并不能帮助医生提高效率。

## 解读

- "技术可行"与"经营有效"是两个独立判断：本案例通过的是可行性测试、未通过价值测试，正是 [[concepts/AI场景评估四标准]] 两条标准分离的实证；
- Jean 以此说明场景判断"要做很多验证……预判不一定会准确"（与 [[findings/旅行社AI场景分化案例]]、[[findings/餐饮采购预测失败案例]] 同属其验证方法论证据链）；
- 也呼应 [[concepts/咨询做what-why技术做how]]：先在真实工作流中确认 AI 节点是否创造净收益。

**证据强度**：单案例、从业者亲历，置信度 medium；未独立复核。