# Wiki 变更日志（Append-Only Log）

按时间顺序记录每一次 `ingest`、`compose`、`refactor` 与 `lint` 操作，便于审计知识库演进与回溯。

## [2026-12-25] ingest | 初始全量编译：埃德蒙短视频文案写作知识库（63 课 + 52 张表格）

- **原始归档（Bronze）**：将从飞书云文档完整抓取的 63 篇原文（含 52 张还原 Markdown 表格，约 62.7 万字）只读归档至 `raw-original/`。
- **双版本原始素材（Silver）**：
  - `raw-ai/`：完成全部 63 篇高密度结构化去噪提纯，注入统一 YAML Frontmatter 与 `raw-original/` 溯源链接。
  - `raw-human/`：完成全部 63 篇深度改写重编（精编电子书风格，去除口语啰嗦、新增核心导读卡、保留全部实战案例与精排表格）。
- **SOP 工具箱知识库（Gold）**：
  - 按短视频文案生产流水线划分 8 大主题域，跨课去重合并编译为 44 张标准 8 段式可执行 SOP/模板页。
  - 编写 4 套端到端文案拼装与复盘闭环 Playbooks（`wiki/playbooks/`）。
  - 建立根目录治理契约 `AGENTS.md`、全局索引 `wiki/index.md` 与自动化校验脚本 `scripts/lint_wiki.py`。
