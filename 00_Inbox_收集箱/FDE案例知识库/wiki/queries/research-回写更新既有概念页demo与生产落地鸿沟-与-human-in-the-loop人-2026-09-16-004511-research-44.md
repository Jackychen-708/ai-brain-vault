---
type: query
title: "Research: 回写更新既有概念页：Demo与生产落地鸿沟 与 human-in-the-loop人在回路"
created: 2026-09-16
origin: deep-research
tags: [research]
---

# Research: 回写更新既有概念页：Demo与生产落地鸿沟 与 human-in-the-loop人在回路

# Demo 与生产落地鸿沟 与 human-in-the-loop 人在回路（综合更新）

本页整合来自 ZenML、Towards Data Science、Udacity、StackAI、Orkes、PADISO、Kore.ai、Bizzdesign、EAPJ、Oracle 与 Techment 的资料，用于回写既有概念页 [[Demo与生产落地鸿沟]] 与 [[human-in-the-loop人在回路]]。这些资料集中在 2025–2026 年 LLM agent 生产化的语境下，补全两个概念在工程实践、架构模式与组织治理上的证据。

## [[Demo与生产落地鸿沟]] 更新

### 鸿沟的成因

ZenML 将“demo”与“久经生产考验的系统”之间的 gap 描述为 wide and treacherous：让 agent 在受控环境中给出合理回答是一回事，让它持续用真实业务数据完成关键任务是另一回事 [1]。2025 年写一个 AI agent 大约只需 20 行代码，但在企业规模可靠部署才是难点；agent 创建的简单性掩盖了部署的复杂性 [2]。

对 1200 个生产 LLM 部署的分析指出，成功团队与卡在 demo 模式的团队之间的差异，主要不在前沿模型，而在：

- context engineering 优先于 prompt engineering；
- 基础设施级 guardrails；
- 严格的评估实践；
- 软件工程基本功 [1]。

这进一步印证了既有判断：[[Demo与生产落地鸿沟]] 不是模型能力问题，而是工程与治理问题。

### 从 POC 到生产需要补上的工程能力

Towards Data Science 指出的典型场景是：团队在执委会演示了令人印象深刻的多智能体财务助手，现场追问“我们怎么知道它准备好生产了？”却无人能给出质量门 [3]。常见回答“我们手动测试过”“demo 很顺利”“上线后我们会监控”，都不构成可签核、可自动化的 quality gate。问题不在团队不重视质量，而在于 LLM 系统评估本身困难，多智能体架构把它变得更难 [3]。

Udacity 的 POC→生产 webinar 给出了更具体的补课清单：当系统面向超过 10k 用户时，需要解决每会话速率限制、逐用户 PII 处理（护照、支付数据）、agent 不按计划执行时的 fallback、预算不允许时的行为、API 调用成本控制与质量评估。一个 demo/POC 可能一周完成，但生产化可能需要半年甚至更久的工作量 [5]。这与既有概念 [[能跑与能用]] 和 [[Demo初版交付跑偏]] 形成同一谱系：demo 能跑，不等于能用。

### 组织治理视角：AI-added 与 AI-native

Bizzdesign 区分了 AI-added 与 AI-native：AI-added 是在不重设计工作流与决策治理的情况下，把 AI 能力“螺栓式”附加到既有系统上；AI-native 则从设计之初就把 AI 作为参与方，赋予 agent 明确责任与边界 [12]。Kore.ai 的 Agent Productivity Index 2026 发现，82% 的企业报告 agent 在 safeguards 仍存在的情况下自主执行了有后果的动作——这说明“以后再加护栏”的假设已经不安全 [11]。这也意味着 Demo 到生产的鸿沟不仅是技术层，也是组织治理层：如果沿用为人设计的流程，agent 的延迟、交接脆弱性与自主性天花板会很快出现 [11][12]。

## [[human-in-the-loop人在回路]] 更新

### 先提案、后执行（propose-then-commit）与审批状态机

Techment 将 Human-in-the-Loop Architecture 定义为：在高影响动作执行前引入审批检查点，尤其适用于受监管行业与任务关键型工作流 [15]。StackAI 进一步给出核心实践：强制 propose-then-commit，阻止工具调用在审批记录写入前执行 [6]。

“propose”意味着将结构化 action payload 写入 durable store 并展示给 reviewer；“commit”意味着执行工具调用时携带严格检查：idempotency keys、precondition validation、post-action verification。这种分离减少意外副作用，使审批具有实质意义，并防止 agent “先做后问” [6]。

审批流程应建模为 durable state machine，典型状态包括 proposed、pending approval、approved、executing、executed、verified、rejected、rolled back。这是受控自主的核心：agent 可以持续推理，但执行必须由显式状态转换门控 [6]。这与既有概念 [[结构化闭环兜底]] 中的“闭环”直接呼应，也与 [[concepts/不确定性的承担者转移]] 一致——把不确定性在提交前显式转移给审批状态，而不是事后追认。

### 幂等性与重试安全边界

Agent 工具调用至少一次投递；超时、worker 重启、网络分区都会触发重试。没有幂等性时，一次已批准的动作可能执行两次，导致重复扣款、重复订单、重复数据库记录或数据损坏 [6][7][9]。

关键原则包括：

- 使用稳定、由客户端生成的幂等键，标识业务操作而非重试尝试 [9][10]；
- 在执行副作用前检查是否已存在执行结果 [9]；
- 错误分类明确重试语义：500 类瞬时错误可重试；400 类请求错误不应重试；409 冲突可能意味着操作已成功 [10]；
- 记录每次执行的完整上下文与时间戳，测试重启场景 [9]。

这一点直接强化既有页面 [[幂等性与重试策略]]：agent retries 不应被当作 prompt 或模型问题，而是分布式系统边界问题。超时后唯一有用的问题是：重启后的工作流能否证明这一操作已经产生了什么效果 [8]。

### 审批工作流模式与 reviewer 治理

StackAI 列出了可复用的审批模式，至少包括：

- **Pattern 1 工具调用级审批（action-level gate）**：agent 提出工具调用（发邮件、写库、授予权限），批准后才执行。关键实现细节是：批准必须发生在副作用之前，否则只是回溯性审查 [6]。
- **Pattern 2 内容草案审批（draft approval）**：agent 起草内容（邮件、政策回复、报告），人类批准或编辑后再发送/发布。如果 UI 能明显展示 diff 并支持“批准并编辑”，该模式可以非常快 [6]。
- **Pattern 3 双人规则（dual approval）**：两个独立审批人都批准后才执行，适用于高风险操作 [6]。

审批流程本身也会失败：reviewer overload 会导致橡皮图章、延迟或绕过流程，治理随之崩溃。缓解方式包括按角色路由、批处理、仅异常触发、以及提供更短决策时间的 evidence packs [6]。

审批不等于成功，成功也不等于正确。审批流程常见缺口是缺少 rollback 与 verification；只加审批门而不加事后验证，无法保证系统安全 [6]。

### 企业架构中的 HITL 模式

EAPJ 提出面向 agentic GTM 系统的四个生产验证设计模式，其中与 HITL 最直接相关的是：

- **Tool Gateway**：所有 agent 动作经 capability registry 中介，执行认证、日志、速率限制与 schema 校验。它比普通 API Gateway 多两点：意图日志（记录每个动作为什么被采取）与能力范围限定（每个 agent 身份只获得其职能所需的最小能力，而非底层系统的完整 API 面）[13]。
- **Dry-Run Rule**：任何未显式提升为 live 状态的 agentic workflow 必须运行在模拟模式——执行全部逻辑、生成全部输出，但不写入任何 system of record；输出由 human reviewer 批准后才提交 [13]。

这些模式与 [[结构化闭环兜底]]、[[Agent友好环境五要素]] 高度一致。风险路由也是 HITL 的关键：Bizzdesign 描述 agent 在识别依赖、归属、合规风险后，将高风险动作路由给 review，低风险步骤才允许继续 [12]。这为公司内部“人在回路”的强度分级提供了参考。

## 与既有 wiki 页面的关联

- 本页为 [[Demo与生产落地鸿沟]] 补充了外部来源中的评估难题、软件工程基础、生产化工作量与 AI-native 治理证据。
- 本页为 [[human-in-the-loop人在回路]] 补充了 propose-then-commit、审批状态机、幂等性、审批模式、Tool Gateway 与 Dry-Run Rule。
- [[幂等性与重试策略]] 获得跨来源支撑：幂等键、错误语义与“分布式系统边界”定位。
- [[结构化闭环兜底]] 中的“闭环”对应 propose→execute→verify→rollback，“兜底”对应 Dry-Run 与 approval gate。
- [[能跑与能用]] 与 [[Demo与生产落地鸿沟]] 形成同义强化：demo 能跑，生产才是能用。
- [[concepts/不确定性的承担者转移]] 对应审批状态机：把不确定性从系统转给人，而不是在副作用发生后追认。
- [[AI-native组织判据]] 与本页 AI-added vs AI-native 的区分直接相关；HITL 应作为架构组件，而非附加层 [12][15]。

## 矛盾、缺口与待确认项

- **Safeguards 有效性问题**：Kore.ai 数据显示 82% 企业即使有 safeguards 仍发生自主执行有后果动作 [11]；StackAI 则强调只要审批在副作用前发生，流程就安全 [6]。两者并不直接矛盾，但提示：仅靠人审批门可能不够，需要结构性 guardrails、能力范围和降级路径。
- **多智能体评估缺乏统一标准**：Towards Data Science 提出 offline evaluation 框架，但承认非确定性多智能体系统评估困难 [3]。目前没有跨团队通用的 quality gate 标准。
- **来源截断**：StackAI 列出五个可复用审批模式，但现有材料只完整展开前三个 [6]。后两个模式有待补全。
- **工作量估计为单一专家观点**：Udacity 的“demo 一周 vs 生产半年”是经验估计 [5]，可视为量级参考，不应作为精确工期。
- **AI-native 迁移路径不完整**：EAPJ 提到 five-stage migration model，但资料中未展开各阶段内容 [13]；AI-added→AI-native 的具体迁移方法仍缺少可执行框架。

## 建议进一步来源

- ZenML LLMOps Database 中的完整案例数据，用于核实 1200 个生产部署的六类模式 [1]。
- Kore.ai Agent Productivity Index 2026 原始报告，用于确认 82% 与 safeguards 失效的具体条件 [11]。
- StackAI 完整五个审批模式与 state machine 推荐状态的文档 [6]。
- EAPJ 文章全文中的四个生产模式与五阶段迁移模型细节 [13]。
- Udacity 完整 webinar 录像中的 POC→production 清单，包含 rate limiting、PII、fallback、cost controls 等具体实践 [5]。
- 更多失败复盘：duplicate charges、corrupted data 的案例研究，尤其是 PADISO 提到的数万英镑损失复盘 [9]。
- 受监管行业（金融、医疗）中 HITL 审批与合规的具体实现案例，用于验证 Tool Gateway 与 Dry-Run Rule 在合规环境下的适用性 [13]。
- Oracle Schema Discovery Agent 的 11 步 pipeline 与 schema intelligence layer，作为上下文工程基础设施的案例，有助于理解可靠生产为何依赖语义元数据 [14]。

## References

1. [LLM Agents in Production: Architectures, Challenges, and Best Practices - ZenML Blog](https://www.zenml.io/blog/llm-agents-in-production-architectures-challenges-and-best-practices) — zenml.io
2. [The Agent Deployment Gap: Why Your LLM Loop Isn't Production-Ready (And What to Do About It) - ZenML Blog](https://www.zenml.io/blog/the-agent-deployment-gap-why-your-llm-loop-isnt-production-ready-and-what-to-do-about-it) — zenml.io
3. [Production-Ready LLM Agents: A Comprehensive Framework for Offline Evaluation | Towards Data Science](https://towardsdatascience.com/production-ready-llm-agents-a-comprehensive-framework-for-offline-evaluation) — towardsdatascience.com
5. [Why Agentic AI Projects Fail: Moving from POC to Production ...](https://www.youtube.com/watch?v=3ygNuc0DdPM) — youtube.com
6. [Human-in-the-Loop AI Agents: How to Design Approval Workflows for Safe and Scalable Automation - StackAI · AI Agents for the Enterprise](https://www.stackai.com/insights/human-in-the-loop-ai-agents-how-to-design-approval-workflows-for-safe-and-scalable-automation) — stackai.com
7. [Idempotency in Conductor Workflows | Orkes Docs](https://orkes.io/content/idempotency) — orkes.io
8. [Artificial Intelligence & Deep Learning | AI agent tool retries are a lot more difficult than people may think | Facebook](https://www.facebook.com/groups/DeepNetGroup/posts/2916202708772592) — facebook.com
9. [Idempotent Tools for Agents: Surviving Retries and Restarts | PADISO Blog](https://www.padiso.co/blog/building-idempotent-tools-for-long-running-agents) — padiso.co
10. [The Idempotency Problem in Agentic Tool Calling](https://tianpan.co/blog/2026/04/19/idempotency-agentic-tool-calling-saga-deduplication) — tianpan.co
11. [What is an AI-native organization? How to build an AI-native enterprise](https://www.kore.ai/blog/what-is-ai-native-organization-benefits-examples) — kore.ai
12. [What Is an AI-Native Enterprise? Operating Model Design Foundations Explained](https://bizzdesign.com/blog/designing-ai-native-enterprise) — bizzdesign.com
13. [The AI-Native Enterprise: Rearchitecting Your GTM Stack for Agent-Driven Operations - Enterprise Architecture Professional Journal](https://eapj.org/the-ai-native-enterprise-rearchitecting-your-gtm-stack-for-agent-driven-operations) — eapj.org
14. [Schema Discovery Agent (Building the Data Foundation for Enterprise NL2SQL and Agentic AI) | cloud-infrastructure](https://blogs.oracle.com/cloud-infrastructure/schema-discovery-agent-for-nl2sql-ai) — blogs.oracle.com
15. [AI-Native Application Architecture for Enterprise AI](https://www.techment.com/blogs/ai-native-application-architecture) — techment.com

## Related
- [[queries/research-转录术语校正与-langgraphclaude-codevibe-coding-独-2026-09-16-002621-research-17]]
