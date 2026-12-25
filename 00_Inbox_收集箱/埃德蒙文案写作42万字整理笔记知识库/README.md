# 埃德蒙短视频文案写作 SOP 工具箱（Compiled LLM Wiki）

本仓库基于埃德蒙短视频文案写作知识库（63 课 + 52 张内嵌表格）重构而成，采用 **三层架构（Bronze / Silver 双版本 / Gold SOP Wiki）**，面向 **Coding Agent / IDE** 原生读写与人类精读。

## 目录结构与规模统计

| 目录 / 文件 | 定位 | 规模 | 入口 |
| --- | --- | --- | --- |
| `AGENTS.md` | Schema 治理契约与 AI 读写工作流规范 | 1 份 | [AGENTS.md](./AGENTS.md) |
| `wiki/` | **Gold 层**：可执行 SOP 工具箱 + 4 套端到端 Playbooks | 48 页（约 160,213 字） | [wiki/index.md](./wiki/index.md) |
| `raw-ai/` | **Silver-AI 层**：精简去噪、带 Frontmatter 的 AI 专用源稿 | 63 篇（约 175,031 字） | [raw-ai/README.md](./raw-ai/README.md) |
| `raw-human/` | **Silver-Human 层**：全量深度改写重编的精编电子书版 | 63 篇（约 213,592 字） | [raw-human/README.md](./raw-human/README.md) |
| `raw-original/` | **Bronze 层**：飞书原始抓取归档（严格只读） | 63 篇（约 627,352 字） | [raw-original/README.md](./raw-original/README.md) |
| `scripts/lint_wiki.py` | 自动化健康检查（Frontmatter / 零断链 / 索引覆盖） | 1 份 | [lint_wiki.py](./scripts/lint_wiki.py) |

## 快速开始

### 给 AI Agent 使用
1. 先读取 [AGENTS.md](./AGENTS.md) 了解读写契约。
2. 再读取 [wiki/index.md](./wiki/index.md) 定位任务对应的 Playbook 或模块 SOP。
3. 每次增量写入或修订后运行校验：
   ```bash
   python3 scripts/lint_wiki.py
   ```

### 给人类精读使用
- 系统通读全套课程：从 [raw-human/README.md](./raw-human/README.md) 开始。
- 实战写稿速查工具箱：直接从 [wiki/index.md](./wiki/index.md) 查找对应阶段的 SOP、公式与避坑清单。
