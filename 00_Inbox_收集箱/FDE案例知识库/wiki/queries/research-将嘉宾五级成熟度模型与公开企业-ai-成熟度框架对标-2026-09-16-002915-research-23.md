---
type: query
title: "Research: 将嘉宾五级成熟度模型与公开企业 AI 成熟度框架对标"
created: 2026-09-16
origin: deep-research
tags: [research]
---

# Research: 将嘉宾五级成熟度模型与公开企业 AI 成熟度框架对标

# 嘉宾五级成熟度模型与公开企业 AI 成熟度框架对标

本文尝试将 Datawhale FDE 实战营中嘉宾提出的“企业 AI 落地五级成熟度模型”（下称“嘉宾模型”，见 [[企业AI落地五级成熟度模型]]）与 Gartner、McKinsey、PwC、AIM²、中国团体标准/国家标准计划及学术文献中的公开 AI 成熟度/就绪度框架进行对标。由于已有库里嘉宾模型的逐级定义尚未展开，本文的对标以公开框架为主，并明确标注需要人工核实的部分。

公开框架的差异与共识，有助于判断嘉宾模型在“客户需求判断—场景选择—交付策略”这一链路中的定位，尤其是它与 [[企业客户AI需求分层]]、[[客户筛选与预期管理]]、[[AI场景评估四标准]] 等概念的衔接关系。

---

## 一、嘉宾五级成熟度模型

嘉宾模型来自 Datawhale FDE 实战营第二课“企业AI落地的客户需求判断与实战经验分享”（2026-08-12），分享者涉及 [[李思]]、[[苏鹏]]。该课程沉淀出的 [[企业AI落地五级成熟度模型]] 与 [[FDE前沿部署工程师]] 的实践方法绑定，用于判断企业客户当前所处的 AI 落地阶段，并据此决定交付方案、资源投入和预期管理。

从现有索引的关联概念看，嘉宾模型更接近一种**供应商/咨询视角的诊断工具**：它不追求对企业战略、治理、数据、技术、文化等做全面能力审计，而是聚焦“这个客户处于哪一级、该怎么接、能不能接、怎么收尾”。这一点与 [[培训切入与DiscoveryWorkshop]]、[[需求翻译]]、[[真实需求挖掘]]、[[Demo到生产的技术架构]] 等概念高度关联。

目前待核实的关键点是：嘉宾模型的五级具体名称、每级判定标准和升级条件。后文对标将把“供应商诊断视角”作为其核心定位，而非逐字复述其等级定义。

---

## 二、公开 AI 成熟度/就绪度框架盘点

### 1. Gartner AI Maturity Model

Gartner 的 AI 成熟度模型是公开资料中出现频率最高的框架之一，但版本与命名并不统一：

- 中文资料中，该模型被描述为五级：临时、基础、标准化、协作、自适应 [1]；
- 多篇芬兰学术论文引用的 2019 版则使用五级：**Awareness → Active → Operational → Systemic → Transformational** [3][4]；
- 2025/2026 年的 Gartner 评估工具则转向**七支柱打分**，支柱包括 strategy、data、governance、engineering、operating model、culture、AI product/value，每项 1–5 分 [2]；
- Gartner 2024 年第四季度调研显示，高 AI 成熟度企业的平均得分为 4.2–4.5，低成熟度企业仅为 1.6–2.2 [5]。

Gartner 版的成熟度逻辑与嘉宾模型的部分目标一致：都试图回答“组织现在在哪里、下一步该往哪里走”。但 Gartner 更强调企业级能力建设，尤其突出治理、工程实践和数据就绪 [1][5]。

### 2. McKinsey AI 转型与 AI 成熟度相关研究

McKinsey 没有给出单一线性五级模型，但通过“AI 转型宣言的 12 条法则”和历次 State of AI 调研，形成了可对标成熟度的能力框架：

- 真正的优势来自可持续能力建设，而非某项技术 [6]；
- 高管团队的 AI 素养是转型首要任务 [6]；
- 每场 AI 转型本质上是人才转型，强调“30-70 人才配置原则” [6]；
- 流程重构对 EBIT 增长作用最显著 [7]；
- 2026 年调研显示，44% 企业已实现全企业部署，但仅 6% 可被归类为“AI 高绩效企业”（至少 5% 的 EBIT 增长归因于 AI）[8]；
- 仅 37% 受访者表示 AI 对 EBIT 有正面贡献，个人生产力提升和企业财务回报之间存在明显断层 [8]。

McKinsey 的发现对嘉宾模型的启发在于：**企业处于某个成熟度等级，不一定能自动转化为可验收、可回款、可持续的项目价值**。这与 [[Demo与生产落地鸿沟]] 和 [[先项目管理再接AI]] 的实战判断高度一致。

### 3. PwC AI 就绪度评估

普华永道在 2026 年 6 月发布《人工智能就绪度评估：企业AI转型的前置诊断与准备指南》，首次把“就绪度（AI Readiness）”与“成熟度（AI Maturity）”做了明确区分：

- **AI 就绪度**：事前评估，判断企业是否具备启动或持续推进 AI 项目的基本条件，不盲目对标最佳实践；
- **AI 成熟度**：事后评估，对企业已有 AI 能力和落地成果做成熟度测评 [11]。

PwC 的框架包含**六个维度、28 项指标、五级就绪度**：L1 观望级、L2 探索级、L3 筑基级、L4 充分级、L5 领先级。其评估采用“基石约束原则”——战略与治理任一显著落后，都会对整体等级封顶或降级 [11]。

这套“事前/事后”之分对理解嘉宾模型非常重要：嘉宾模型常用于 FDE 项目开项前的客户判断，因此更接近就绪度评估的用途，而不是单纯的成熟度回顾。

### 4. AIM² 中国企业应用 AI 成熟度模型

上海交通大学安泰经济与管理学院与中银科技金融学院课题组发布的 AIM²（AI Adoption Maturity Model），是少见的中国本土、以应用和价值为导向的框架：

- **五级**：L1 探索试验 → L2 局部赋能 → L3 体系优化 → L4 生态重构 → L5 认知引领；
- **六维**：战略、组织、数据、技术、应用、商业价值；
- 核心路径是“从 +AI 到 AI+” [10]。

AIM² 的行业分析显示：中国金融、汽车、健康、零售四大行业多数企业仍处于 L2 局部赋能或 L1–L2 之间的过渡期；数据与商业转化能力脱节、ROI 衡量体系缺位是普遍问题 [10]。

该模型与嘉宾模型最大的共同点在于**都强调场景和商业价值闭环**，与 [[AI场景评估四标准]] 中“值得做、做得成、能持续运营”的筛选逻辑形成直接呼应。

### 5. 中国团体标准与国家标准计划

中国在 2025–2026 年密集出现 AI 成熟度/就绪度相关标准，覆盖工业与通用场景：

- **T/ZJEI 016-2026《工业企业人工智能就绪度评价体系》**：包含战略与组织、数据采集与基础设施、数据基础、网络与信息化基础、技术能力、业务场景、人才与治理七个一级维度；其中特别把“核心生产设备数据采集覆盖率”“PLC 设备部署启用率”等工业指标纳入 [13]。
- **T/CECC 51-2025《人工智能管理能力成熟度模型及评估方法》**：设定战略与治理、数据集、资源保障、风险管理、业务应用、人工智能系统生存周期、安全可信、合规管理八个能力域，并给出初始级、规范级、协同级、创新级、引领级五级要求 [14]。
- **20255438-T-469《人工智能 企业智能化成熟度评估模型》**：国家标准计划，由全国信息技术标准化技术委员会归口，处于研制阶段 [15]。

这些标准更偏“企业能力域全覆盖”和“合规/风险管理”，与嘉宾模型偏交付判断的视角形成互补而非替代关系。

### 6. 学术框架与中小企业情境模型

除了主流咨询机构框架，学术文献还提出了更细化的模型：

- E-AIMM（Enhanced AI Maturity Model）以 CMMI 为底，提出战略、数据、技术、人才文化、产品服务创新、运营、生态系统七个维度、五级（Initial, Developing, Defined, Managed, Optimized），批评现有模型忽视组织就绪度、数据治理、生态外部性等 [12]。
- 芬兰健康科技 SME 研究提出 **AI curious / AI embracing / AI catering 三分类模型**，从“企业如何使用 AI”而非线性成熟度出发，为中小企业提供了更轻量的自我定位框架 [3]。

后者与嘉宾模型面对的客户群有部分重叠：大量 FDE 项目服务的是数字化基础薄弱的 SME，而非已经具备体系化 AI 能力的大型企业。因此，嘉宾模型若只做五级线性判定，可能不足以覆盖“AI catering”这类把 AI 作为主营产品的少数客户。这是值得补充的观察点。

---

## 三、对标分析

### 1. 等级结构对标

由于嘉宾模型的等级描述暂未在库中展开，下表以公开框架为主，嘉宾模型列仅标注“待人工核对”，避免编造具体级别语义。

| 框架 | 等级数 | 等级/阶段命名 |
|---|---|---|
| 嘉宾模型 | 5 | 待人工核对，见 [[企业AI落地五级成熟度模型]] |
| Gartner（2019 学术引用版） | 5 | Awareness, Active, Operational, Systemic, Transformational [3][4] |
| Gartner（中文资料版） | 5 | 临时、基础、标准化、协作、自适应 [1] |
| AIM² | 5 | L1 探索试验、L2 局部赋能、L3 体系优化、L4 生态重构、L5 认知引领 [10] |
| PwC AI 就绪度 | 5 | L1 观望级、L2 探索级、L3 筑基级、L4 充分级、L5 领先级 [11] |
| T/CECC 51-2025 | 5 | 初始级、规范级、协同级、创新级、引领级 [14] |
| E-AIMM | 5 | Initial, Developing, Defined, Managed, Optimized [12] |

从等级数量上看，五级是主流选择。但等级语义差异明显：

- Gartner 2019 版以“AI 是否进入生产、是否业务 DNA 化”为轴；
- AIM² 以“从企业内部到行业生态、再到跨行业引领”为轴；
- PwC 以“准备条件是否充分、能否稳定产出价值”为轴；
- 中国标准 T/CECC 51-2025 则明显强化治理与创新阶段。

嘉宾模型若用于咨询交付，可能更接近“客情成熟度”而非“组织能力成熟度”，因此其等级切换点需要结合 [[客户筛选与预期管理]]、[[需求范围收敛与蔓延]] 去理解，不能与 AIM² 或 Gartner 的组织级等级做机械对应。

### 2. 维度覆盖对标

公开框架维度数量与侧重存在较大差异：

| 框架 | 核心维度 | 侧重 |
|---|---|---|
| 嘉宾模型 | 待展开，但可关联需求分层、场景筛选、项目管理 | 供应商交付视角 |
| Gartner 七支柱 | strategy, data, governance, engineering, operating model, culture, AI product/value [2] | 企业全面能力 |
| AIM² 六维 | 战略、组织、数据、技术、应用、商业价值 [10] | 应用与商业价值导向 |
| PwC 六维 | 战略、治理、人才、数据、技术、文化 [11] | 前置就绪条件 |
| T/ZJEI 016-2026 | 战略组织、数据采集设施、数据基础、网络信息化、技术能力、业务场景、人才治理 [13] | 工业企业落地 |
| T/CECC 51-2025 | 战略治理、数据集、资源保障、风险管理、业务应用、AI 系统生存周期、安全可信、合规管理 [14] | 管理能力与合规 |
| E-AIMM 七维 | 战略治理、数据、技术、人才文化、产品创新、运营、生态 [12] | 多维组织转型 |

嘉宾模型缺少公开维度清单，但从相邻概念看，它更看重：

- 客户是否有真实需求，而非“会用 AI”；
- 客户当前业务/数据条件能否支持项目启动；
- 项目验收与回款路径是否清晰。

这些内容在公开框架中通常分布在意向确认、应用场景识别、投资优先级判定、ROI 度量等指标下；但很少像嘉宾模型那样，把“该不该接这个单”作为显性决策变量。这可能是嘉宾模型最独特的实践价值。

### 3. 关键共识

多个框架虽然命名不同，但在以下节点上高度一致：

- **数据可用性与质量是首要瓶颈**：Gartner 调研中，34% 低成熟度企业和 29% 高成熟度企业都将数据列为实施 AI 的主要挑战 [5]；McKinsey 将数据产品化列为规模化起点 [6]；AIM² 指出数据维度普遍薄弱 [10]；PwC 也将数据作为六大就绪维度之一 [11]。
- **治理与信任是规模化前提**：Gartner 强调跨职能治理委员会、道德准则和可观测性 [1]；McKinsey 第十条法则直接说“没有信任，就没有部署 AI 的资格” [6]；T/CECC 51-2025 单独设安全可信、合规管理和风险管理能力域 [14]。
- **多数企业卡在试点到规模化的过渡带**：AIM² 显示大量企业处于 L2 局部赋能或 L1–L2 [10]；McKinsey 调研显示仅 6% 是高绩效企业 [8]；芬兰 SME 研究中，绝大多数企业停在 Awareness/Active 或 AI curious/AI embracing 阶段 [3]。
- **ROI 与价值衡量体系普遍缺位**：AIM² 中商业维度得分最低；Gartner 调研中 63% 高成熟度企业有指标，而低成熟度企业很少 [5]；PwC 把 ROI 评估作为战略层的核心指标之一 [11]。

这些共识可以回填到嘉宾模型的使用语境中：当[[Datawhale]] 的 FDE 从业者去判断客户时，不能仅看客户有没有 AI 预算或有没有试点，还要看其数据、治理和价值闭环条件。否则很容易掉进 [[Demo初版交付跑偏]]、[[Demo与生产落地鸿沟]] 的陷阱。

### 4. 关键差异与冲突

- **Gartner 模型版本混乱**：来源 [1] 的中文表述为“临时、基础、标准化、协作、自适应”，而来源 [3][4] 的 Gartner 2019 版为“Awareness, Active, Operational, Systemic, Transformational”。两种命名无法直接互译，需回溯 Gartner 原报告确认是否为同一模型的不同翻译或不同版本。
- **成熟度 vs 就绪度的逻辑倒置**：PwC 明确区分“事前就绪度”和“事后成熟度” [11]；而 Gartner、AIM²、T/CECC 51-2025 等多被用作事后或现状评估。嘉宾模型若用于开单前，应在命名和指标上避免与“企业大而全成熟度”混淆。
- **企业视角 vs 供应商视角**：Gartner、McKinsey、AIM²、PwC 主要服务企业自评或转型规划；嘉宾模型则是咨询/交付方对外做客户筛选。两者在“是否包含供应商自身的交付风险评估”上存在根本差异。
- **中国标准与全球框架侧重不同**：T/ZJEI 016-2026 出现“PLC 设备部署启用率”“核心生产设备数据采集覆盖率”等强工业指标 [13]，而 Gartner 和 E-AIMM 更强调战略、文化、生态。这说明成熟度框架必须在行业和监管语境中本地化，不能照搬。这也与 [[最佳实践不可照搬]] 的课程判断一致。
- **“高绩效”和“高成熟度”统计口径不一致**：McKinsey 2026 调研称仅 6% 企业是 AI 高绩效企业 [8]；Gartner 2025 调研则有 45% 高成熟度企业项目持续三年以上等数据 [5]。两者的高成熟度/高绩效定义和样本不同，直接比较易误导。

---

## 四、与既有知识图谱的连接

嘉宾模型不是孤立存在的，它可以与库中多个概念形成互证：

- [[企业客户AI需求分层]]：嘉宾模型的分级，本质是客户需求分层的另一层表达。
- [[客户筛选与预期管理]]：只有先判断客户处于哪一级，才能决定是否接单以及如何设定验收预期。
- [[AI场景评估四标准]]：与 AIM² 中“高频次、高价值、高感知”的黄金三角 [10] 及 PwC 的“投入小、见效快、数据基础好”场景选择原则 [11] 可交叉验证。
- [[不是所有问题都需要AI]]：若客户处于较低成熟度却追求高阶 AI 项目，FDE 应首先判断脚本/规则或传统数字化是否更合适，这与 [[数字化成熟度自检]] 和 [[先项目管理再接AI]] 一致。
- [[Demo与生产落地鸿沟]]：对应 Gartner 的 Active→Operational 跨越，也是 PwC 就绪度评估强调“可规模化落地”的原因 [11]。
- [[模型能力边界认知]]：McKinsey 和马库斯等公开框架都强调“用技术解决真实业务问题”，而不是单点追模型参数 [6]；嘉宾模型在需求判断阶段也承担同样的纠偏功能。
- [[FDE前沿部署工程师]]：嘉宾模型是 FDE 岗位实践的方法论基础之一，公开框架可以补充其“为什么需要看战略、治理、数据”的理论依据。

---

## 五、缺口与待核实事项

1. **嘉宾模型的五级名称、定义、升级判定标准未在已有资料中展开**。需要从 Datawhale FDE 实战营第二课完整录播、讲义或经人工确认的笔记中补齐。
2. **Gartner 版本混淆**：建议找到 Gartner 原报告（AI Maturity Model and Roadmap: Accelerate Your AI Journey to Excellence）和 2019 年《The CIO's Guide to Artificial Intelligence》进行版本比对。
3. **AIM²、PwC、T/ZJEI、T/CECC 等框架的完整指标和权重尚未公开全文**。尤其是 AIM² 只发布简版，行业雷达图细节可能缺失 [10]；PwC 的 28 项指标细节在来源 [11] 中仅部分列出。
4. **McKinsey 与 Gartner 的“高成熟度企业占比”数据差异**尚无解释，后续需要明确样本口径、时间和“成熟度”定义。
5. **嘉宾模型尚未回答“中小企业如何跨级”的问题**。芬兰 SME 三分类 [3] 和 E-AIMM 的生态、人才维度 [12] 提示，五级线性模型可能无法充分覆盖小微企业客户分型，尤其是不以 AI 为核心业务、仅做辅助提效的客户。

---

## 六、建议补充来源

- **Gartner 原报告与评估问卷**：AI Maturity Model and AI Roadmap Toolkit、AI Maturity Assessment 问卷全文。
- **Gartner 2025 调研原始图表**：用于核实高成熟度企业占比、七支柱得分分布等数据。
- **McKinsey 完整版《McKinsey Global Survey on the State of AI》2026 报告**，以及《麦肯锡讲全球企业数字化》（Rewired）第二版中六大能力体系的详细定义。
- **AIM² 完整版报告**：上海交通大学课题组发布的《中国企业应用AI成熟度 AIM² 模型报告》全文。
- **PwC《人工智能就绪度评估：企业AI转型的前置诊断与准备指南》完整 PDF**。
- **国家/团体标准全文**：T/ZJEI 016-2026、T/CECC 51-2025、国家标准计划 20255438-T-469 的正式文本。
- **Datawhale FDE 实战营第二课原始讲义与录播**：用于精确补充嘉宾模型五级定义，并与本文对标结果合并。

---

## 参见

- [[企业AI落地五级成熟度模型]]
- [[企业客户AI需求分层]]
- [[客户筛选与预期管理]]
- [[AI场景评估四标准]]
- [[需求翻译]]
- [[不是所有问题都需要AI]]
- [[Demo与生产落地鸿沟]]
- [[先项目管理再接AI]]
- [[数字化成熟度自检]]
- [[模型能力边界认知]]
- [[培训切入与DiscoveryWorkshop]]
- [[最佳实践不可照搬]]
- [[Datawhale]]
- [[FDE前沿部署工程师]]

---

## 参考文献

[1] 库：Gartner AI 成熟度和路线图报告 - 加速您的 AI 卓越之旅。The Digital Insurer。  
[2] Gartner AI Maturity Model and AI Roadmap Toolkit。us.headtopics.com，2026-09-02。  
[3] Alnajjar, M. *Artificial Intelligence Solutions in Finnish Health-Tech SMEs: Usage, Needs, and Challenges*。Theseus，2023。  
[4] Hamza, M. A. *Integration of Artificial Intelligence into Safety, Health & Environment (SHE) Management*。Theseus，2025。  
[5] Gartner调研显示，45%具备高AI成熟度的企业将AI项目持续运营三年以上。电子创新网，2025-07-09。  
[6] AI转型宣言：领先者的12条法则。McKinsey Greater China。  
[7] 麦肯锡全球AI调研：企业AI部署现状(上篇)。McKinsey Greater China。  
[8] 44%的企业已实现AI全企业部署，你的组织在哪一档？。McKinsey Greater China。  
[9] 麦肯锡全球人工智能最新调研：AI在中国企业的落地进展如何？中国AI往哪发力？。McKinsey Greater China。  
[10] 中国企业应用AI成熟度 AIM² 模型报告（简版）。上海交通大学安泰经济与管理学院/中银科技金融学院，2025。  
[11] 普华永道。人工智能就绪度评估：企业AI转型的前置诊断与准备指南。2026年6月。  
[12] Chandra, S. *Examining Shortcomings of Existing AI Maturity Models for Enterprises and Proposing an Enhanced Multi-Dimensional AI Maturity Framework*。Journal of AI ML and Data Science，2026-07-14。  
[13] T/ZJEI 016-2026 工业企业人工智能就绪度评价体系。国家数字标准馆，2026-06-08。  
[14] T/CECC 51-2025 人工智能管理能力成熟度模型及评估方法。国家数字标准馆，2025-12-30。  
[15] 20255438-T-469 人工智能 企业智能化成熟度评估模型。国家数字标准馆，2025-10-05。

## References

1. [库：Gartner AI 成熟度和路线图报告 - 加速您的 AI 卓越之旅 - The Digital Insurer](https://www.the-digital-insurer.com/zh-CN/library/library-gartner-ai-maturity-roadmap-report-accelerate-your-journey-to-ai-excellence/) — the-digital-insurer.com
2. [Gartner AI Maturity Model and AI Roadmap Toolkit](https://us.headtopics.com/news/gartner-ai-maturity-model-and-ai-roadmap-toolkit-87325009) — us.headtopics.com
3. [Artificial Intelligence Solutions in Finnish Health-Tech SMEs: Usage, Needs, and Challenges](http://theseus.fi/handle/10024/800365) — theseus.fi
4. [Integration of Artificial Intelligence into Safety, Health & Environment (SHE) Management](http://theseus.fi/handle/10024/907927) — theseus.fi
5. [Gartner调研显示，45%具备高AI成熟度的企业将AI项目持续运营三年以上 | 电子创新网](https://new.eetrend.com/content/2025/100592971.html) — new.eetrend.com
6. [AI转型宣言：领先者的12条法则 – McKinsey Greater China](https://www.mckinsey.com.cn/ai%e8%bd%ac%e5%9e%8b%e5%ae%a3%e8%a8%80%ef%bc%9a%e9%a2%86%e5%85%88%e8%80%85%e7%9a%8412%e6%9d%a1%e6%b3%95%e5%88%99/) — mckinsey.com.cn
7. [麦肯锡全球AI调研：企业AI部署现状(上篇) – McKinsey Greater China](https://www.mckinsey.com.cn/%e9%ba%a6%e8%82%af%e9%94%a1%e5%85%a8%e7%90%83ai%e8%b0%83%e7%a0%94%ef%bc%9a%e4%bc%81%e4%b8%9aai%e9%83%a8%e7%bd%b2%e7%8e%b0%e7%8a%b6%e4%b8%8a%e7%af%87-%e9%87%8d%e5%a1%91%e7%bb%84%e7%bb%87%e6%9e%b6/) — mckinsey.com.cn
8. [44%的企业已实现AI全企业部署，你的组织在哪一档？ – McKinsey Greater China](https://www.mckinsey.com.cn/44%e7%9a%84%e4%bc%81%e4%b8%9a%e5%b7%b2%e5%ae%9e%e7%8e%b0ai%e5%85%a8%e4%bc%81%e4%b8%9a%e9%83%a8%e7%bd%b2%ef%bc%8c%e4%bd%a0%e7%9a%84%e7%bb%84%e7%bb%87%e5%9c%a8%e5%93%aa%e4%b8%80%e6%a1%a3%ef%bc%9f/) — mckinsey.com.cn
9. [麦肯锡全球人工智能最新调研：AI在中国企业的落地进展如何？中国AI往哪发力？ – McKinsey Greater China](https://www.mckinsey.com.cn/%e9%ba%a6%e8%82%af%e9%94%a1%e5%85%a8%e7%90%83%e4%ba%ba%e5%b7%a5%e6%99%ba%e8%83%bd%e6%9c%80%e6%96%b0%e8%b0%83%e7%a0%94%ef%bc%9aai%e5%9c%a8%e4%b8%ad%e5%9b%bd%e4%bc%81%e4%b8%9a%e7%9a%84%e8%90%bd%e5%9c%b0/) — mckinsey.com.cn
10. [中国企业应用AI成熟度](https://pdf.dfcfw.com/pdf/H3_AP202509211747864912_1.pdf?1758477507000.pdf=) — pdf.dfcfw.com
11. [企业AI转型的前置诊断](https://30295522.s21i.faiusr.com/61/ABUIABA9GAAgo6-z0QYowNvv-QU.pdf) — 30295522.s21i.faiusr.com
12. [Examining Shortcomings of Existing AI Maturity Models for Enterprises and Proposing an Enhanced Multi-Dimensional AI Maturity Framework](https://doi.org/10.51219/jaimld/shibaji-chandra/688) — doi.org
13. [T/ZJEI 016-2026-工业企业人工智能就绪度评价体系-国家标准馆·国家数字标准馆](https://www.ndls.org.cn/standard/detail/f678a63490b84d85e359f719eb5287ea) — ndls.org.cn
14. [T/CECC 51-2025-人工智能管理能力成熟度模型及评估方法-国家标准馆·国家数字标准馆](https://www.ndls.org.cn/standard/detail/655a0ee086a59162c20520194a89a836) — ndls.org.cn
15. [20255438-T-469-人工智能 企业智能化成熟度评估模型-国家标准馆·国家数字标准馆](https://ndls.cnis.ac.cn/standard/detail/d8243352fcae87502f8f05165ec15c72) — ndls.cnis.ac.cn
