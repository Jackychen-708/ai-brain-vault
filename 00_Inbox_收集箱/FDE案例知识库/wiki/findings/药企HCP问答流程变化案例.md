---
type: finding
title: 药企 HCP 问答：AI 引入催生新审核步骤与部门职责变化
source: "[[sources/16-datawhale-fde实战营--32-datawhale-fde实战营第四课什么样的-ai-场景值得做--17k8d1u]]"
confidence: medium
replicated: null
tags: [案例, 药企, HCP, human-in-the-loop, 合规]
related: [Kevin, human-in-the-loop人在回路, AI场景评估四标准, 药企医药助手销售陪练拒绝案例]
created: 2026-09-16
updated: 2026-09-16
sources: ["Datawhale FDE实战营/Datawhale FDE实战营第四课：什么样的 AI 场景值得做？ .md"]
---

# 药企 HCP 问答：AI 引入催生新审核步骤与部门职责变化

## 背景

[[entities/Kevin]] 举例的真实场景：一家药企要做给医生用的 AI 问答交互产品——HCP（Healthcare Professional）在交互中更清楚地了解药企产品，甚至询问"我的病人遇到这种状况该怎么解释"等药理问题。药企的特殊性在于合规极严，"不能随便瞎回答问题"。

## 流程设计要点

- 药品/产品知识有对应部门负责，需接入；
- 需在 User Journey 中设计 **human in the loop**（[[concepts/human-in-the-loop人在回路]]）：可先由合规 agent 做初筛，但"问到什么样的问题需要引入合规部门审查"必须预先定义；
- 内容需分类：偏营销的内容 vs 偏学术的内容，什么情况下可以发什么，需明确规则。

## 关键发现

**因为有了 AI，流程中多出了以前不存在的"人审核"步骤**——以前是审核好的东西直接发；现在大模型生成内容，需要人介入审核。流程的变化进一步导致**部门职责的变化**：合规部门原本"一脸懵"，不知业务部门要搞什么，却因流程涉及而被动卷入并承担新职责。

## 解读

- 端到端 AI 场景中"流程 owner 找谁"比数字化时代更难（[[concepts/AI场景评估四标准]] 第三条的实证）；
- 大型企业 AI 转型需在启动前争取各部门/主管领导支持，否则执行与验收都会受阻——主持人苏鹏的现场总结。

**证据强度**：从业者亲历的具体项目观察，置信度 medium；未独立复核。另注：本课另一药企案例（第二课的 [[findings/药企医药助手销售陪练拒绝案例]]）主题为需求拒绝，两者主体不同，不应混淆。