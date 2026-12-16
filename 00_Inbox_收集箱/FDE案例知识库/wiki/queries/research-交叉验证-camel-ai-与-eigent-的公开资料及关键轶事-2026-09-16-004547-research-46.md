---
type: query
title: "Research: 交叉验证 CAMEL-AI 与 Eigent 的公开资料及关键轶事"
created: 2026-09-16
origin: deep-research
tags: [research]
---

# Research: 交叉验证 CAMEL-AI 与 Eigent 的公开资料及关键轶事

# CAMEL-AI 与 Eigent：公开资料交叉验证与关键轶事

## 摘要

Eigent 是构建于 [[CAMEL-AI|CAMEL-AI]] 框架之上的开源、本地优先多智能体 workforce 桌面产品，公开定位为 Claude Cowork 的开源替代，常被称作 “open-source Cowork desktop”。[1][3][5][8] 其流传最广的关键轶事是：Anthropic 发布 Claude Cowork 后，Eigent 创始人 Guohao Li 称该产品“杀死了我们的创业产品”，随后决定将产品开源。[6][7][8][9] 多个来源可以交叉印证这一事件与产品定位，但仍在当事人姓名、GitHub 指标、架构细节等方面存在单源或矛盾，需要进一步核实。

## 1. CAMEL-AI 与 Eigent 的定位

- CAMEL-AI 的全称为 “Communicative Agents for ‘Mind’ Exploration of Large-Scale Language Model Society”，官方将其定义为研究智能体 scaling laws 的开源社区与框架，提供 Workforce、Toolkit、Connect to RL 等能力。[4][12][13][14][15]
- Eigent 则在多个公开资料中被明确描述为 “built on top of the CAMEL-AI framework”，面向开发者、研究者与团队，强调对 AI agent 基础设施的控制、隐私与灵活性。[1][3]
- 因此，Eigent 并非 CAMEL-AI 的简单改名，而是在 CAMEL-AI 的框架和 Workforce 架构上构建的产品化多智能体 workforce。[1][5]

关于从 CAMEL-AI 到 Eigent 的演进，YouTube 视频博主 Sam Witteveen 的叙述称：CAMEL 起初更偏学术，后来转向创业公司，目标始终是构建可测试多智能体架构的系统，Eigent AI 正是从中产出的产品。[2] 这一叙述属于二手观察，官方资料未直接确认完整的公司史。

## 2. 关键轶事：Claude Cowork 冲击与开源决定

### 触发

Anthropic 于 2026 年 1 月为 Max 订阅用户推出 Claude Cowork，价格约为 $100–200/月。[8] 该产品被认为与 Eigent 的多智能体桌面工作流产品高度同质。[6][8]

### 核心声明

多个来源引用同一句关键声明：

> “Anthropic Claude Cowork just killed our startup product. So we did the most rational thing: open-sourced it. Meet Eigent.”

该声明被归于 Guohao Li，Eigent 创始人，同时被多个二手资料称为 CAMEL-AI 的创作者/作者。[6][7][8][9] 其中 X 平台原文来自 [9]，LinkedIn 与 AI 评论站则对原帖做了转述和解读。[6][7][8]

### 背景解释与解读

Sam Witteveen 的视频补充：Anthropic 发布 Cowork 后，Guohao 意识到团队无法与 Anthropic 这样的大公司直接竞争，因此做出了开源等激进决定。[2]

LinkedIn 评论将这一事件解读为“平台整合杀死了 wrapper startup”：模型公司正在纵向整合 stack，初创公司不再输在功能，而是输在集成面和分发渠道。[6] 同一来源还提到，这是 2026 年 AI builder 的重要信号之一。

此外，有评论将 Eigent 的开源行为与 NanoClaw、OpenClaw 类比：当强商业产品发布后，开源社区往往迅速提供免费替代品。[8]

## 3. 产品定位与公开能力

Eigent 的公开特性在多个来源中基本一致：

- 多智能体工作流并行执行 [1]
- 集成 200+ Model Context Protocol (MCP) 工具或自定义集成 [1]
- 本地部署与 “Bring Your Own Key” 支持自定义模型 [1]
- 可选 [[human-in-the-loop人在回路|human-in-the-loop]] 交互 [1]
- 完全数据所有权与隐私：除非用户明确分享，数据保持本地 [1]
- 企业浏览器与终端自动化，面向内部工具、dashboard 与 legacy 系统 [5]
- 明确作为开源 Cowork 替代品 [3][5][8]

从部署形态看，Eigent 的本地部署、自带密钥、数据不出域与 [[云端本地与混合部署选型|云端、本地与混合部署选型]] 直接相关；其可选人回路也可纳入 [[Agent友好环境五要素|Agent 友好生产环境五要素]] 的评估框架。作为“开源替代能否长期可维护”的问题，还可从 [[Demo到生产的技术架构|从 demo 到生产：技术架构不能跳过]] 与 [[能跑与能用|能跑 vs 能用]] 的角度理解。

## 4. 架构说明：可验证程度有限

目前公开材料只足以确认 Eigent 采用了粗粒度的“CAMEL Workforce + 浏览器/终端自动化 + MCP”架构：

- Eigent 官方博客说明，其利用 CAMEL 的 Workforce 架构处理多步骤企业任务，并具备浏览器自动化、终端自动化与 MCP 集成能力。[5]
- CAMEL 官网将 Workforce 定义为“为真实 agent workforce 建模，包含角色、层级和长程任务”。[13]
- 一个较早的 CAMEL 社区项目将 CAMEL 多智能体架构概括为 “Task Driven” 模块与 “Dynamic Environment Maintenance” 模块，但这并不等同于 Eigent 的官方架构。[4]
- YouTube 视频的时间戳显示存在 “Camel AI Workforce Architecture” 与 “Browser Automation Architecture” 两段，但转录文字没有给出完整组件细节。[2]

因此，更细的模块边界、状态管理、安全模型等仍缺一手文档支撑。

## 5. 采用数据、市场反应与批评

- 一篇 Sliq 评论称，Eigent 截至 2026 年 3 月初约有 12,900 GitHub stars、1,500 forks、2,139 commits，并在上线当日新增约 2,000 stars。[8] 但该组数字仅来自单一评论源，需以 GitHub 仓库实时数据为准。
- 视频博主称 xAI 方面有人联系团队，并称 CAMEL 团队多年研究受到社区关注，尤其是模型与 harness 结合构建多智能体系统的方向。[2] 该说法来自单个视频，且自动转录中的 “Xai” 可能指 xAI，需核实。
- 主要批评包括：
  - 支持生态较薄：Eigent 只有 GitHub README、Discord 与零散博客，而 Claude Cowork 拥有官方支持站、教程和第三方指南。[8]
  - 迭代速度差距：Cowork 在六周内推出 scheduled tasks、plugins、enterprise admin tools 与 Windows support；Eigent 维护者较少，差距可能扩大。[8]
  - 可持续性风险：免费开源替代能否长期跟上商业产品，仍未得到证明。[8]

## 6. 矛盾与资料缺口

1. **当事人姓名矛盾**：多数来源将开源决定归于 Guohao Li [2][6][9]，但 [10] 的 Facebook 摘要将 “Claude killed our startup” 归于 Ira Bodnar。现有材料无法判断这是同团队两人分别发声、两起独立事件，还是聚合错误，应标记为待核实。
2. **GitHub 指标单源**：[8] 提供的 star/fork/commit 数据与时间点没有其他来源独立验证。
3. **转写可靠性**：YouTube 自动转录中的 “Xai” 很可能指 xAI，但 [2] 未提供原文或后续确认。
4. **架构细节不足**：官方博客 [5] 只描述到 CAMEL Workforce + 浏览器/终端自动化 + MCP 层面，缺组件图、执行图和权限边界。
5. **外部 RL 资料的相关性边界**：CAMEL-AI 官方强调 “Connect to RL” 与研究生态 [12][13]，外部 Agentic RL 综述中的 AgentGym-RL 框架可作为理解其 RL 研究方向的背景 [11]，但它未直接提到 Eigent，不应视为对 Eigent 的验证。

## 7. 建议补充来源

- Eigent 官方 GitHub 仓库 README、`docs/` 与 architecture blog 原文。
- Guohao Li 的原始 X 推文线程及后续回复。
- Anthropic Claude Cowork 官方发布公告、定价页与路线图。
- Hacker News 原帖评论区，以获取开发者反馈与反驳。
- 使用 Wayback Machine 对 Eigent GitHub 指标做带时间戳查证。
- 查找 Ira Bodnar 的原始帖文，澄清 [10] 与 Guohao Li / Eigent 的关系。
- 如需研究本地模型路径，补充 GLM-4.7 在浏览器/终端 agent benchmark 的官方评估。

## 相关页面

- [[CAMEL-AI|CAMEL-AI]]
- [[Eigent|Eigent]]
- [[human-in-the-loop人在回路|human-in-the-loop]]
- [[Agent友好环境五要素|Agent 友好环境五要素]]
- [[云端本地与混合部署选型|云端、本地与混合部署选型]]
- [[Demo到生产的技术架构|从 demo 到生产：技术架构不能跳过]]
- [[能跑与能用|能跑 vs 能用]]

## References

1. [Launch: Eigent – Open-Source Local-First Multi-Agent Workforce Built on Camel-AI | Hacker News](https://news.ycombinator.com/item?id=44736010) — news.ycombinator.com
2. [Beating Cowork with Open Source Cowork](https://www.youtube.com/watch?v=-UoxWCsqIa0) — youtube.com
3. [Eigent: The Open Source Cowork Desktop - Local and ...](https://github.com/eigent-ai/eigent) — github.com
4. [GitHub - camel-ai/multi-agent-streamlit-ui: CAMEL framework-based multi-agent system for task-driven and dynamic environments · GitHub](https://github.com/camel-ai/multi-agent-streamlit-ui) — github.com
5. [Eigent + Z.ai GLM-4.7](https://www.eigent.ai/blog/eigent-open-source-cowork-meets-zai-glm-4-7) — eigent.ai
6. [#claude #cowork #trends #futureofwork #futureofai #aitrends #aicommunity #aceai #aiforeveryone #openai | Sumit Kumar Singh](https://www.linkedin.com/posts/sumitkumarsingh_claude-cowork-trends-activity-7417909777453744128-bWMt) — linkedin.com
7. [Eigent: The Open-Source Answer to Claude Cowork - AI @ Sulat.com](https://ai.sulat.com/eigent-the-open-source-answer-to-claude-cowork-d81f5e083358) — ai.sulat.com
8. [Eigent Review: Is the Open-Source Cowork Worth It?](https://getsliq.com/blog/eigent-review-open-source-cowork) — getsliq.com
9. [Guohao Li on X: "Anthropic Claude Cowork just killed our startup ...](https://x.com/guohao_li/status/2010899322825744745) — x.com
10. [“Claude killed our startup.” That's what Ira Bodnar, founder of ... - Facebook](https://www.facebook.com/thestartupjourney/posts/claude-killed-our-startupthats-what-ira-bodnar-founder-of-san-franciscobased-ryz/1320993543382219) — facebook.com
11. [Agentic RL: Frameworks and Best Practices](https://cameronrwolfe.substack.com/p/agentic-rl) — cameronrwolfe.substack.com
12. [Scaling Environments for Agents](https://www.camel-ai.org/blogs/scaling-environments-for-agents) — camel-ai.org
13. [CAMEL-AI | Finding the Scaling Laws of Agents | CAMEL-AI](https://www.camel-ai.org) — camel-ai.org
14. [Medium](https://codemaker2016.medium.com/revolutionizing-ai-collaboration-exploring-the-camel-framework-for-autonomous-multi-agent-systems-26d2428020b7) — codemaker2016.medium.com
15. [Building a Multi-Agent System with CAMEL AI](https://www.analyticsvidhya.com/blog/2024/12/multi-agent-system-with-camel-ai) — analyticsvidhya.com

## Related
- [[queries/research-回写更新既有概念页demo与生产落地鸿沟-与-human-in-the-loop人-2026-09-16-004511-research-44]]
