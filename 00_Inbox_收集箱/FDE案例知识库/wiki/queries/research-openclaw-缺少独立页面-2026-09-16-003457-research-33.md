---
type: query
title: "Research: OpenClaw 缺少独立页面"
created: 2026-09-16
origin: deep-research
tags: [research]
---

# Research: OpenClaw 缺少独立页面

# OpenClaw

OpenClaw（曾用名 Clawdbot、Moltbot、Warelay）是一个开源、本地优先的 AI Agent 框架，由奥地利开发者 Peter Steinberger 于 2025 年 11 月创建。它将消息平台作为主要用户界面，在用户自己的设备上自主执行任务，被广泛称为"真正能干活的数字员工"。截至 2026 年上半年，OpenClaw 已成为 GitHub 历史上增长最快的开源项目之一，星标数超越 React 与 Linux，登顶全球开源软件项目榜 [5][7][15]。

## 命名变迁与时间线

OpenClaw 的命名史堪称开源项目品牌合规的典型案例。项目最初于 2025 年 11 月 24 日以 **Warelay** 之名发布，随后围绕"Claude-first"身份改名为 Clawd，再演变为 Clawdbot——这个名字让项目在 2026 年 1 月于 AI 开发者社区中彻底爆发 [10]。

| 时间 | 名称/事件 | 说明 |
|---|---|---|
| 2025-11-24 | Warelay | Peter Steinberger 初始发布，随后改名为 Clawd、Clawdbot [10] |
| 2026-01-26 | Clawdbot | Clawdbot 热度的巅峰期 [10] |
| 2026-01-27 | Moltbot | Anthropic 以"Clawd"与"Claude"的视觉和语音相似性为由提出商标要求，项目被迫改名。Steinberger 当日宣布"Molt fits perfectly — it's what lobsters do to grow" [7][8] |
| 2026-01-27~29 | ClawHavoc | 技能注册表发现 341 个恶意技能，成为 AI 供应链安全领域最大级别事件之一 [10] |
| 2026-01-30 | OpenClaw | 最终改名。同日发布 CVE-2026-25253 一键远程代码执行漏洞补丁。Steinberger 宣布"the lobster has molted into its final form" [10] |
| 2026-02-14 | OpenClaw Foundation | Steinberger 宣布加入 OpenAI，项目移交非营利基金会托管，OpenAI 承诺在 MIT 许可下保持开源 [6][10] |
| 2026-03-02 | 247,000 星 | GitHub 星标数记录为 247,000，fork 数 47,700 [10] |
| 2026-03-03 | 250,000 星 | 超越 React 的星标数 [7] |
| 2026-03-16 | NVIDIA NeMoClaw | 在 GTC 上亮相 [7] |

关于星标数的具体数据在不同来源间存在差异：来源 [5] 和 [15] 分别记载"25 万"与"27 万"；来源 [7] 在文章内同时出现 116,000 与 347,000+ 两组矛盾数据，可能对应不同时间节点的快照；来源 [18] 记录为 315K Stars / 60.3K Forks / 19,302 Commits。这些差异反映了项目增长的极端速度，以及各来源撰写时间的异步性。

## 核心定位与设计哲学

OpenClaw 的核心定位是"在您的机器上运行的开放代理平台，可从您已经使用的聊天应用中工作" [3]。它明确区别于 ChatGPT 等对话式 AI：用 Steinberger 的话来说，"ChatGPT 告诉你该怎么做，而 OpenClaw 直接帮你做完了" [5]。

OpenClaw 与大模型的本质差异在于其自主执行能力。传统大模型每次对话从零开始，而 OpenClaw 提供了一套机制，让用户在日常聊天中与 AI 持续沟通，积累记忆、定义人格和习惯，形成"有记忆、有作息、有专长且可主动执行的个人超级助手" [15]。21 经济网的报道将其通俗地概括为："大模型很聪明，但不认识你……相当于雇了个超级顾问，但每天早上都会失忆" [15]。

## 技术架构

OpenClaw 在技术上有三个大多数 AI Agent 不具备的显著特征：完全开源（MIT 许可）、本地优先（记忆以 Markdown 文件形式存储在本机）、自主调度（无提示状态下可自主运行的心跳守护进程） [4]。它通过消息平台开箱即用地集成 Slack、Telegram、WhatsApp 等，并通过简单的 SKILL.md 系统支持社区构建的技能 [4]。

来源 [18] 总结了四层架构：

- **Channel Layer（通道层）**：WhatsApp / Telegram / Slack / Discord 等消息平台
- **Gateway（网关控制面）**：WebSocket 通信，状态管理、执行编排、会话路由
- **LLM Brain（大模型层）**：Claude / GPT-4o / Qwen / Llama / Ollama 等模型
- **Skills Toolbox（技能工具箱）**：Shell / Browser / File / Canvas / Voice

来源 [15] 则从用户视角归纳为"用户交互层、核心处理层、数据存储层、平台适配层"四层，实现"自然语言指令→自主执行"的闭环。

OpenClaw 采用"心跳机制"实现真正自主调度：持续在线，根据指令自主规划执行步骤，遇到问题自动纠错调整方案，完成后主动反馈结果 [5]。

## 关键能力

### 模型无关性

OpenClaw 不绑定任何单一模型，兼容 OpenAI GPT 系列、Anthropic Claude、通义千问、DeepSeek、月之暗面、以及本地部署的 Ollama 开源模型。用户只需配置一次 API Key 即可随时切换 [5]。

### 全渠道交互

Gateway 网关模块适配了微信、Telegram、Slack、飞书、Discord、邮件等 50+ 主流通讯平台。用户日常用什么软件聊天，就能用什么软件给 OpenClaw 发指令 [5]。最新版本还新增了 Twitch 插件（针对直播场景）和 Google Chat 插件（面向企业协作） [3][9]。

### 本地环境操作

OpenClaw 可以访问本地文件系统、执行 shell 命令、调用本地 API——这些能力在云端 AI 助手中无法实现 [9]。具体能力包括文件整理、邮件管理、浏览器自动化、日程管理、数据查询、内容创作等 [11]。

## 安全挑战

OpenClaw 的本地执行架构使其在部署不慎时风险极高。来源 [4] 明确指出："the architecture that makes OpenClaw powerful also makes it risky if deployed carelessly"。

主要安全议题包括：

- **Prompt injection 未解问题**：作者特别提醒，prompt injection 在整个行业都是未解决的问题。既然 OpenClaw 能访问本地文件和执行命令，安全配置必须认真对待 [9]。
- **CVE-2026-25253**：一键远程代码执行漏洞，在改名为 OpenClaw 的当日发布补丁 [10]。
- **ClawHavoc 事件**：技能注册表被植入 341 个恶意技能，成为 AI 供应链安全领域最大级别事件之一 [10]。
- **企业级安全差距**：来源 [13] 强调，Klarna 使用的是经过严格安全审查的商业 API，而非"把最高系统权限开放给外部的开源工具"，这两件事性质相差很远。企业部署时应使用独立设备或 Docker 容器，设置 API 消费上限，避免部署在存有重要数据的主力电脑上 [15]。

## 生态体系与衍生项目

OpenClaw 在几个月内催生出大量衍生品。来源 [1] 的技术横评梳理了 14 个代表性 Claw 系项目：

- **官方工具链**：ClawHub（技能市场）、ClawRouter（据称节省 92% 推理成本）、ClawWork（AI 经济测试）
- **极简轻量派**：NanoBot（4000 行 Python）、NanoClaw（3000 行 TS）、TinyClaw（AI 伴侣 + 人格系统）
- **Rust 性能安全派**：IronClaw（WASM 沙箱）、Spacebot（五进程并发）、ZeroClaw（5MB 内存、10ms 冷启动）
- **嵌入式硬件派**：PicoClaw（树莓派）、zclaw（ESP32、888KB 固件）
- **垂直领域派**：RosClaw（ROS2 机器人）、CoPaw（阿里巴巴团队，钉钉/飞书/QQ 全接入）

在中国市场，腾讯云和阿里云迅速上线了一键部署服务；月之暗面推出云端版 Kimi Claw，MiniMax 发布 MaxClaw [19]。来源 [13] 记载国内已出现 148 个以上的微信交流群。

## 应用场景

### 个人场景

OpenClaw 作为 7×24 小时私人智能助理，覆盖文件管理、日程管理、邮件处理、浏览器自动化、数据查询、内容创作、生活服务七类场景 [11]。典型案例包括：

- **航班值机自动化**：查找证件文件 → 提取信息 → 填写表单 → 完成值机并发送登机牌 [11]
- **活动智能推荐**：拍照发送海报 → 识别活动信息 → 查看日历 → 建议参与时间 → 搜索评价 [11]
- **批量文档处理**：PPT 批量转 PDF → 提取摘要 → 整理统一格式 [11]

### 企业场景

企业应用涵盖智能客服、办公自动化、系统集成、数据处理、合规管理、内部运维六个场景 [11]。但来源 [13] 提醒，CUA 在企业级领域"仍然无法解决复杂业务的自动化，RPA 仍然是流程自动化的中流砥柱"。

### 成本考量

来源 [20] 给出成本参考：AWS 免费方案可免费运行 12 个月，之后 t2.micro 实例每月约 8-10 美元；本地部署完全消除服务器成本，API 使用费每月可低至 15-25 美元。但来源 [15] 提醒，"养虾"的隐性成本——硬件投入、模型 API 调用费、前期配置时间、持续养成投入——"加在一起不是小数目"。

## 行业影响与趋势

来源 [12] 中，明略科技副总裁李梦林总结了 OpenClaw 预示的四大趋势：

1. **从"对话"到"执行"的能力质变**：AI 进入任务执行阶段，7×24 小时后台运行，自主完成跨应用、跨平台任务。
2. **从"单一 Agent"到"多智能体协同"**：一个 Gateway 管理多个独立 Agent，各自拥有独立身份、记忆和工具。更深远的趋势是"异构 Agent 的专业化协同"。
3. **从"流程编排"到"智能涌现"**：AI Agent 是给定目标和工具、自主规划执行路径的全新范式，灵活性更强、可扩展性更好。
4. **利益再分配**：OpenClaw 的"自带代理"模式触发了 AI 产业链的利益博弈。海外模型厂商限制接入，中国模型厂商主动拥抱，为中国 AI 生态打开了结构性窗口。

来源 [13] 的判断更为尖锐："一只龙虾的历史使命，是点火，不是燎原。燎原的那个，还没出现。"文章认为 OpenClaw 本质上验证了 Computer Use Agent 品类的爆发，但企业级的安全、稳定之门尚未建立。

## 对比与选型

来源 [18] 将 OpenClaw 与主流竞品对比：在主动调度（Heartbeat + Cron）、消息平台集成（20+）、本地环境访问（完整文件/系统操作）三个维度上，OpenClaw 显著优于 CrewAI、AutoGPT 和 ChatGPT Plus。

来源 [11] 则与智谱 AutoGLM 对比：OpenClaw 在文件处理、邮件管理、办公自动化方面优势明显，但在移动端操作、网购下单、社交互动方面不如 AutoGLM。选择 OpenClaw 的用户画像为：主要在 PC/桌面环境工作、重视数据隐私和本地存储、需要整合多种通讯平台、硬件配置较好（4 核 CPU、4GB+ 内存）。

## 部署方式

主流部署方式包括本地部署与云端部署两种 [15]：

- **本地部署**：将 OpenClaw 运行在个人电脑（如 Mac Mini）或家庭服务器上，能力更强、融合更深，但需要一定技术基础。安装命令为 `curl -fsSL | bash`，通常 3-4 分钟完成 [20]。
- **云端部署**：安装在云服务器（如 AWS EC2）上，更稳定、风险较低。国内腾讯云、阿里云已提供一键部署服务 [19]。

来源 [15] 对普通上班族的建议相当务实：如果完全没有命令行经验，"现阶段直接上手 OpenClaw 本地部署的挫折感会很强"，更务实的选择是先尝试 Kimi Claw 或 MaxClaw 等封装产品。同时提醒，为了省下 10 分钟点击时间却要花 2 小时盯着 AI 别出错，"在经济学上也是完全不划算的"。

## 参见

- [[AI起源于物理世界终回物理世界]]
- [[实体消费人机协同边界]]
- [[补课成本]]

## 待补充来源

- OpenClaw Foundation 的官方治理文档
- OpenClaw 安全最佳实践完整文档（官网提及但未在现有来源中展开）
- Peter Steinberger 加入 OpenAI 后的官方声明原文
- ClawHavoc 安全事件的独立技术复盘
- 中国模型厂商与 OpenClaw 兼容性的系统基准测试

## References

1. [OpenClaw 开源生态全景解读：14 个AI Agent 项目，从56 万行到888KB](https://www.youtube.com/watch?v=qWfYa5m4wHM) — youtube.com
3. [OpenClaw官方解密：开源AI Agent 智能体平台的蜕变之路_开源_xianggll-AtomGit开源社区](https://gitcode.csdn.net/69b38c2c0a2f6a37c596f424.html) — gitcode.csdn.net
4. [What Is OpenClaw? Complete Guide to the Open-Source ...](https://milvus.io/blog/openclaw-formerly-clawdbot-moltbot-explained-a-complete-guide-to-the-autonomous-ai-agent.md) — milvus.io
5. [25 万Star 封神！OpenClaw：真正能干活的开源AI，本地免费跑](https://cloud.tencent.com/developer/article/2648255) — cloud.tencent.com
6. [OpenClaw 2026: Latest Version, Changelog & Updates](https://petronellatech.com/blog/openclaw-ai-agent-guide-2026) — petronellatech.com
7. [OpenClaw Complete Guide 2026 (Formerly Moltbot/ClawdBot)](https://www.jitendrazaa.com/blog/ai/clawdbot-complete-guide-open-source-ai-assistant-2026) — jitendrazaa.com
8. [Clawdbot, Moltbot, OpenClaw: Why the name changed twice - LumaDock](https://lumadock.com/blog/clawdbot-moltbot-openclaw-rebrand) — lumadock.com
9. [目前最火的 AI 助手 Clawdbot 又又又改名了 并且发布新版本 - JaguarJack - 博客园](https://www.cnblogs.com/catchadmin/p/19553102) — cnblogs.com
10. [Clawdbot to OpenClaw: The Honest 2026 Comparison Guide | Articles | o-mega](https://o-mega.ai/articles/clawdbot-the-ultimate-guide-to-your-personalized-ai-agent-2026) — o-mega.ai
11. [OpenClaw 完全指南OpenClaw是2026年爆火的开源本地优先AI代理平台，通过自然语言指令实现PC全功能自动 - 掘金](https://juejin.cn/post/7603671627000692776) — juejin.cn
12. [专家解读 | 从OpenClaw看中国AI Agent落地：企业应用的机遇与挑战（下）-明略科技](https://www.mininglamp.com/news/7299) — mininglamp.com
13. [OpenClaw爆火，Computer Use Agent爆发 - OFweek人工智能网](https://m.ofweek.com/ai/2026-03/ART-201700-8420-30682699.html) — m.ofweek.com
15. [OpenClaw爆火，一文看懂“养虾热”背后七大关键问题 - 21经济网](https://www.21jingji.com/article/20260312/herald/633714488e8d33b800165d8174df7d51.html) — 21jingji.com
18. [OpenClaw 深度使用报告：315K Star 开源 AI Agent 框架全面解析-腾讯云开发者社区-腾讯云](https://cloud.tencent.com/developer/article/2639789) — cloud.tencent.com
19. [OpenClaw登顶后，Agent悄悄杀死了“应用”-36氪](https://m.36kr.com/p/3709890881975048) — m.36kr.com
20. [OpenClaw(前身為 Clawdbot)：30分鐘打造個人AI助理 - 完整安裝指南](https://www.alphamatch.ai/zh/blog/clawdbot-installation-guide) — alphamatch.ai

## Related
- [[queries/research-交叉验证-camel-ai-与-eigent-的公开资料及关键轶事-2026-09-16-004547-research-46]]
- [[queries/research-workbuddy工具名为逐字稿转写真实产品名待核实-2026-09-16-003533-research-31]]
