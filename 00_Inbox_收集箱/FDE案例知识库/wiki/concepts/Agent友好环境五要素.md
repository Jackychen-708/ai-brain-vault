---
type: concept
title: Agent 友好（AI-native）生产环境五要素
tags: [Agent, AI-native, 企业架构, MCP, Skill]
related: [陈彤, 结构化闭环兜底, 幂等性与重试策略, 不确定性的承担者转移, RAG-Workflow-Agent三件套, 云端本地与混合部署选型]
created: 2026-09-16
updated: 2026-09-16
sources: ["Datawhale FDE实战营/Datawhale社区FDE实战课第十课：从 Demo 到生产：一次企业 AI 架构选择与部署复盘.md"]
---

# Agent 友好（AI-native）生产环境五要素

[[陈彤]] 在 [[Datawhale]] FDE 实战课第十课提出的核心方法论：要让 Agent 在生产环境稳定运行，环境需具备五个要素。[[木水]] 概括为三点——结构化、闭环、兜底（见 [[concepts/结构化闭环兜底]]）。

## 一、Skill

企业 SOP 和内部沉淀的 Workflow 需要被定义成足够清楚的 Skill：

- 什么时候可以使用、什么时候不该使用
- 需要什么输入、预期输出是什么
- 有哪些限制
- 可能以什么方式失败或退出

## 二、MCP 与 Function 的语义

Agent 需要调用企业知识库、RAG、数据库和各种工具，因此：

- Function Name、Description、前置条件与副作用必须清楚。
- 特别要区分**幂等与非幂等操作**：查询类函数可安全重复调用；数据库写入可能不幂等，失败后不能盲目重试。
- 系统必须定义：是否应重试、能否安全重试、重试前是否需要 Human in the Loop 由人批准（详见 [[concepts/幂等性与重试策略]]、[[concepts/human-in-the-loop人在回路]]）。

## 三、企业内部数据

- 文档不能只是"能被找到"，还要经过归类、补充标题、Description、大纲与时间线。
- 模型一次读入海量文档可能产生幻觉，需要**多层信息压缩**，让 Agent 逐层定位真正需要的文档。
- 数据库要通过清晰的 Database / Table / Column 命名、字段枚举和来源信息，帮助 Agent 判断该用哪张表、哪些字段。

## 四、稳定的执行环境

- Agent 所需的 Key 和 Token 要被妥善托管。
- Agent Runtime 的状态应当可控。
- 每一步动作可追溯、可审计；Log 能还原它执行过什么，并在问题发生后恢复现场（重放机制）。

## 五、结构化反馈

- 系统不能只返回 500、403 之类笼统错误码，要提供足够明确的 Error Message。
- Agent 拿到反馈后才能判断：重试、请求人工帮助，还是执行其他策略。

## 选型时的环境成熟度评估维度

Agent 项目选型在准确率、延迟、并发、成本、数据安全之外，还应评估（必须在 Agent 接入前与业务方确认）：

- 系统是否具备完整的 System Discovery，能否向 Agent 暴露自身能力
- Function 的副作用和幂等性是否清楚
- 数据库字段是否有业务语义、是否提供 Agent 可读的 Schema
- Function 调用后能否返回真实状态，而不是只有一个 200
- 权限和职责边界是否明确
- 发生错误后有没有 Error Handling 机制

## 关联

- 缺少这五要素是 [[concepts/不确定性的承担者转移]] 所述"PoC 好、上线差"的主要根因。
- 三件套组合见 [[concepts/RAG-Workflow-Agent三件套]]；部署层面见 [[concepts/云端本地与混合部署选型]]。