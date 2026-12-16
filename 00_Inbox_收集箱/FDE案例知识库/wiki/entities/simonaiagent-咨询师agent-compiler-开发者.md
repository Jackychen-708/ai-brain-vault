---
type: entity
title: "Simon（AI/Agent 咨询师，Agent Compiler 开发者）"
tags: [人物, 咨询师, Agent, FDE]
related: [agent-compiler, Regina, innovaker, 员工知识蒸馏, 信息与知识区分, AI输出准确性保障, AI实习生定位, 规则与灵活性平衡, human-in-the-loop, FDE理想团队协作模式, AI转型切入点选择, AI产品用户错位案例]
created: 2026-09-16
updated: 2026-09-16
sources: ["Datawhale FDE实战营/Datawhale FDE实战营第三课：企业AI落地中的知识梳理与应用讨论-2026年08月26日.md"]
---
# Simon（AI/Agent 咨询师，Agent Compiler 开发者）

## 身份与职业路径
- 计算机专业出身；先后从事交易平台开发、对冲基金量化、咨询、自主创业，之后回到金融。
- 现状：同时开展 AI/Agent 咨询服务与自研 [[agent-compiler|Agent Compiler]] 项目（自然语言直接生成可用 Agent）。
- 咨询业务覆盖：从偏策略到偏落地的 AI/Agent 产品与解决方案；面向客户与内部 FDE 的培训。
- 转录说明：姓名在转录中写作"赛梦"（对应转录"说话人1"）。

## 本课中的主要贡献
- **客户画像**：电信、媒体、金融多行业，普遍存在工作流自动化需求（合同检索、信息汇总、数据分析），希望用智能体整合内部知识与数据。
- **中外对比**：海外中型以上企业 AI 推进力度较大、阶段不一；国内受行业属性影响，普及程度略低。
- **知识沉淀技术路径**：梳理常用分析案例与表格关系 → semantic layer 语义层 → Agent memory 沉淀使用习惯 → 回放员工操作生成 skill。详见 [[员工知识蒸馏]]。
- **信息与知识区分**：SOP 与文件是信息，用 RAG（转录作"rack"）检索；AI 需要的是更高一层的决策知识。详见 [[信息与知识区分]]。
- **准确性保障**：任务边界划分（不用单一 Agent 包揽）、observability 思考链路观测与 control 对照实验。详见 [[AI输出准确性保障]]。
- **AI 实习生定位**：AI 是 non-deterministic、基于概率的，temperature 调 0 也不完全一样。详见 [[AI实习生定位]]。
- **graph 框架落地**：用 Language Graph（疑为 LangGraph）在关键分叉节点强制路径，节点内给 AI 自由度；并指出规则集需随模型能力演化调整。详见 [[规则与灵活性平衡]]。
- **案例分享**：[[AI产品用户错位案例]]。
- **human in the loop 论证**：大语言模型维度单一、统计学预测下一句话，不理解正式场景中是否 make sense。详见 [[queries/research-回写更新既有概念页demo与生产落地鸿沟-与-human-in-the-loop人-2026-09-16-004511-research-44]]。
- **FDE 三项能力要求**：基础技术认知、客户痛点理解、行业场景深耕。详见 [[FDE理想团队协作模式]]。