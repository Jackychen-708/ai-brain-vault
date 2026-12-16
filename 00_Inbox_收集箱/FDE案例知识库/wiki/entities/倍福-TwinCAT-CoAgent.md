---
type: entity
title: 倍福 TwinCAT CoAgent
created: 2026-10-06
updated: 2026-10-06
tags: [产品, 工业控制, MCP, 控制代码生成]
related: [三层协议分工OPC-UA-MCP-A2A, 概率模型与确定性执行的权限分离, 罗克韦尔-FactoryTalk-Design-Studio]
sources: ["迈向自适应制造：制造业智能体实践白皮书.md"]
---

# 倍福 TwinCAT CoAgent

## 在源文中的角色

倍福（Beckhoff）的 TwinCAT CoAgent 是白皮书 PART 4「系统可执行」层面**工程侧**的代表产品。

## 源文中的具体论断

- TwinCAT CoAgent **支持 MCP**（模型上下文协议）
- 工程师用**自然语言**就能生成符合工控标准的控制代码，产出可上机的控制程序
- 其价值定位是：把控制代码的**生产门槛降下来**，解决「如何让 AI 产出可上机的控制逻辑」这一工程侧问题

## 同类对照

白皮书在同一节并列了三个层次的案例：

- 工程侧：倍福 TwinCAT CoAgent（本页）
- 部署侧：[[罗克韦尔-FactoryTalk-Design-Studio]]（英伟达 Nano 小语言模型微调，支持边缘与离线部署）
- 运行侧：[[霍尼韦尔-Experion-Cognition]]（AI 辅助控制室，接入实际生产装置）

白皮书同时给出边界条件：AI 与工业系统的打通和集成，需要把概率性的模型与确定性的物理执行在**权限上分开**，智能体产出先经仿真校验与人工审核再进入控制回路，安全回路的最后一道闸门始终留在确定性系统侧。详见 [[concepts/概率模型与确定性执行的权限分离]]。
