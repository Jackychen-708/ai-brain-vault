# AGENTS.md — 埃德蒙短视频文案 SOP 工具箱 LLM Wiki 治理契约

本仓库是一个面向 **Coding Agent / IDE** 的 **Compiled LLM Wiki（纯 SOP 工具箱型）**，基于埃德蒙短视频文案写作方法论（63 课）编译而成。

## 1. 三层架构与真相源边界

| 目录 | 层级 | 定位 | 读写权限 |
| --- | --- | --- | --- |
| `raw-original/` | Bronze（只读归档） | 飞书原始抓取的 63 篇原稿（含 52 张还原表格） | **严格只读，禁止修改** |
| `raw-ai/` | Silver-AI（AI 专用源） | 精简去噪、高密度结构化、带完整 Frontmatter 的 63 篇源稿 | 仅在增量摄取或勘误时更新 |
| `raw-human/` | Silver-Human（人类精编版） | 全量深度改写重编、去除口语啰嗦的精编电子书版本 | 面向人类阅读与人工批注 |
| `wiki/` | Gold（SOP 工具箱知识库） | 按短视频文案生产流水线去重合并的可执行 SOP、公式、模板与 Playbook | **AI 可直接读写与持续演进** |
| `scripts/` | 治理工具 | 自动化 `lint_wiki.py` 健康检查脚本 | 随 Schema 同步维护 |

## 2. 强制格式与链接规范（IDE / Agent 通用）

- **标准 GFM Markdown**：禁止使用 Obsidian 专有语法（禁止 `[[wikilinks]]`、禁止 `> [!callout]`）。
- **标准相对路径链接**：所有跨页引用必须使用标准 Markdown 相对路径，例如 `[5秒完播开篇 SOP](../01-modular-framework/opening-5s-retention.md)`。
- **强制 YAML Frontmatter**：`raw-ai/` 与 `wiki/` 下每一个 `.md` 文件（不含 `README.md`、`index.md`、`log.md`）顶部必须包含合法 YAML Frontmatter。

### `raw-ai/` Frontmatter 规范

```yaml
---
id: raw-01
title: 模块化写作才能有高质量文案
lesson: 1
domain: 01-modular-framework
type: raw-ai
summary: 一句话高密度摘要
keywords: [模块化写作, 文案目的, 功能模块]
source: ../raw-original/01-模块化写作才能有高质量文案.md
---
```

### `wiki/` SOP 页面 Frontmatter 规范

```yaml
---
id: sop-opening-5s
title: 拉高 5 秒完播的开篇模块 SOP
domain: 01-modular-framework
type: sop            # 可选值: sop | playbook | framework | template | checklist
stage: opening       # 流水线阶段: positioning | topic | opening | bridge | body | ending | filming | data | strategy
status: active       # active | draft | deprecated
summary: 一句话说明该模块解决什么问题、何时调用
triggers: [需要提升前5秒完播, 开头留不住人]
sources:
  - ../../raw-ai/02-拉高5s完播的开篇模块.md
  - ../../raw-ai/06-开篇+衔接.md
related:
  - ./bridge-modules.md
---
```

### `wiki/` SOP 页面标准正文模板

每张 SOP 页遵循统一的“可执行工具箱”结构：
1. `# 标题` + 一句话定位
2. `## 适用场景与触发条件`（什么时候调用它、解决什么核心数据指标）
3. `## 核心公式 / 结构模型`（可直接套用的公式、结构表或流程图）
4. `## 执行 SOP 清单`（编号步骤，可直接当 Checklist 执行）
5. `## 话术模板与正反例对照`（高转化模板 + 典型错误 vs 改写示范）
6. `## 上下游模块组合建议`（使用标准相对路径链接关联模块）
7. `## 避坑红线`（高频踩坑与判断标准）
8. `## 溯源`（列出对应的 `raw-ai/` 相对路径）

## 3. Agent 核心工作流

### A. Compose（按 SOP 工具箱写文案 / 选题 / 拆片）
1. **先读索引**：读取 `wiki/index.md`（切勿盲目遍历全部 `raw-original/`）。
2. **选定 Playbook**：根据用户目标（爆流量 / 立人设 / 做涨粉 / 引流转化 / 种草带货）读取 `wiki/playbooks/` 对应总流水线。
3. **按需加载模块 SOP**：沿相对路径读取所需阶段的具体 SOP 页（开篇 + 衔接 + 正文 + 结尾）。
4. **严格按模板与避坑红线出稿**：输出时标明调用了哪些模块 ID，便于用户复盘迭代。

### B. Ingest（新增爆款案例、新课程或复盘写回 Wiki）
1. 新原始资料放入 `raw-original/`（不可修改），并派生对应 `raw-ai/` 标准化文件。
2. 更新或新增对应的 `wiki/` SOP 页面（优先合并去重，不制造重复概念页），补充 `sources` 溯源。
3. 同步更新 `wiki/index.md` 的分类条目与一句话摘要。
4. 向 `wiki/log.md` 顶部/尾部追加一条规范日志：`## [YYYY-MM-DD] ingest | <标题>`。
5. 运行 `python3 scripts/lint_wiki.py` 确保零报错。

### C. Lint（定期健康检查）
运行 `python3 scripts/lint_wiki.py`，自动检查：
- 所有 `raw-ai/` 与 `wiki/` 文件的 YAML Frontmatter 完整性；
- 所有 Markdown 相对路径链接是否存在断链；
- `wiki/index.md` 是否 100% 覆盖 `wiki/` 下所有内容页；
- 是否存在无入链也无索引指向的孤岛页；
- `raw-original/`、`raw-ai/`、`raw-human/` 数量与编号一致性。
