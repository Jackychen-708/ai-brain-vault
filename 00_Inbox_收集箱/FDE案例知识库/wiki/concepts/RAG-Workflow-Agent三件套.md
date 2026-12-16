---
type: concept
title: RAG、Workflow、Agent 三件套：企业最小 AI 化组合
tags: [RAG, Workflow, Agent, 架构选型, 企业AI落地]
related: [陈彤, 木水, Agent友好环境五要素, Workflow不写死与Skill替代, 云端本地与混合部署选型, 跨境电商达人建联AI系统案例]
created: 2026-09-16
updated: 2026-09-16
sources: ["Datawhale FDE实战营/Datawhale社区FDE实战课第十课：从 Demo 到生产：一次企业 AI 架构选择与部署复盘.md"]
---

# RAG、Workflow、Agent 三件套：企业最小 AI 化组合

[[木水]] 提问、[[陈彤]] 回答的企业最小 AI 化三件套分工：

| 组件 | 承担的角色 |
| --- | --- |
| RAG | 提供企业特定 Domain Knowledge，为 Agent 补充必要上下文 |
| Workflow | 承担确定性强的步骤，尤其是**高风险且确定性强**的步骤 |
| Agent | 动态判断、意图识别、工具组合和 Function Call |

## 关键论断

- **三者不是互斥选项，而是可以组合。**
- 系统能否从 Workflow 逐步演进到 Agent，**取决于环境是否 Agent-ready**（见 [[concepts/Agent友好环境五要素]]）。
- [[木水]] 补充选型逻辑：早期选型要控制模型幻觉。纯 Agent 方案可能放大不确定性，Workflow 把任务切成可控的小段，使最终产出更有保障。

## 跨境电商案例中的取舍

- 项目在 2024–2025 年间开展，当时模型的 Agent 能力和调度能力不够强，架构偏 Workflow：Agent 进入 Workflow 的某个节点完成任务，再交给人批准。
- 放弃了让单个 Agent 接管完整链路的激进方案（初次联系达人、收回信、写回复、谈成合作、发送合同理论上都可交给 Agent）——因为业务方更重视**安全性**而不是灵活性。
- 实施 Workflow 时同步建设 AI-native System，未来模型能力增强、幻觉概率降低后，即可平滑过渡到更 Agent 化的系统（见 [[concepts/Workflow不写死与Skill替代]]）。

案例细节见 [[findings/跨境电商达人建联AI系统案例]]。