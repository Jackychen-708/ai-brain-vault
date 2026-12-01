---
videomd: 1
name: mmexport1795787549870
description: 用古装工地和现代管道的反差包装一条供货广告，从挖沟遇难题一路讲到送货、验货和品牌口播。 制作方式（推断）：AI 生成视频 100%
source:
  file: mmexport1795787549870.mp4
  sha256: 1f44aeb9cc65a40330a1a9cb2954eb87b7d2c89342829bf4c002198cf8798e0e
  duration: 23.1
  size: 1920x1080
  fps: 30.0
  aspect: '16:9'
shots: 6
tracks:
  transcript: video/transcript.vtt
lang: zh
made_mix:
  ai_video: 1.0
confidence: 0.766
readers:
- tools
- agent
open_questions: 2
generator:
  name: rea-video
  version: 0.1.0
---

# mmexport1795787549870.mp4

**结论**（推断）：混合制作：AI 生成视频 100%；叠加层：花字、文字标注、图形贴片、字幕（代码/剪辑软件合成）；声音：人声 + BGM 139.7BPM（待确认，倾向现成曲库配乐） + 音效 7 处；剪辑包装：字幕 7 句、花字 2 处、2 个音效卡在文字/贴纸出现上
**讲什么**：用古装工地和现代管道的反差包装一条供货广告，从挖沟遇难题一路讲到送货、验货和品牌口播。
**叙事线**：#01 抓注意 → #02 交代背景 → #03 补信息 → #04-05 给证据 → #06 引导行动
**制作方式**（推断，按时长）：AI 生成视频 100%
**复刻**：AI 视频 6 镜 → 3 个生成单元、3 次 MiniMax H3 / H3 Max 调用

## 下一步

- 复刻：生成、拼接和验收由 Capsule Cinema 负责。`rea-video remake <本目录>` 会交给它，能自动做的先做掉，其余原片占位；`remake/status.md` 逐镜写了还要做什么。拿到新镜头写进 `remake/mine.json` 再跑一次
- AI 类镜头：提示词在 `video/remake.md` 的「生成单元」；要自动生成用 Capsule Cinema：`scripts/remake_reference.py prepare <本目录>`，再 `run <jobs.json> --dry-run`，会计费，先问用户

## 不确定点

- 声音没有 AI 听过（复核只看了画面）：人声是真人还是 TTS 是按波形推断的；音效是从单独分离出的音效轨里找的，类型是按声音特征估的。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（52%），确认方法见「声音」

## 地图

先读本页；要细节时只打开需要的文件。每行是 `路径 | 约 token | 里面有什么 · 什么时候读`，路径相对本目录。

```videomd-map
video/timeline.md | 669 | 时间线：一行一个镜头 · 想知道某段讲什么、哪镜要复核、某镜怎么做
video/content.md | 520 | 内容与结构 · 要讲什么、叙事线、结构时间轴、台词
video/cast.md | 347 | 角色、场景与道具 · 做角色参考图、写首帧提示词
video/sound.md | 659 | 声音 · 人声、BGM、音效、节拍和来源
video/rhythm.md | 379 | 节奏与关键帧 · 切点和转场的时间、镜头长度、画面变化曲线、每镜关键帧
video/packaging.md | 583 | 剪辑包装 · 字幕、花字、贴纸、画中画的时间和样式
video/remake.md | 2870 | 复刻方案 · 生成单元、拍摄场次、代码合成、要准备的真实素材、表演与情绪
video/transcript.vtt | 125 | 台词轨：谁在什么时候说了什么 · 引用台词、做字幕和配音
video/shots/*.md | 587 | 逐镜细节，token 是每个文件的平均值 · 核实某一镜：看得到的、推断和依据、提示词、帧图
breakdown.json | 31707 | 完整原始数据 · 程序读取；模型一般不用打开
shots/ | - | 每镜的联系表和首尾帧 · 看图核实
storyboard.jpg | - | 全片故事板 · 一眼看全片
stems/ | - | 人声、配乐、音效分轨 · 听声音、复刻配音配乐
sfx/ | - | 每处音效的试听片段 · 找同款音效
packaging/ | - | 字幕文件、包装时间轴、贴纸截图 · 复刻字幕和包装
audio.png | - | 声音波形和节拍图 · 看节奏
```

## 读法

- 每行一个镜头：`#编号 起-止(秒) | 键 值 | …`。键后带 `~` 的是工具推断，不带的是画面里看得到或直接测得的。
- `story` 在叙事里的作用和讲的点 · `seen` 画面里看到的 · `act` 表演（情绪、强度、表情）· `camera` 运镜 · `overlay` 叠加层 · `made~` 制作方式（推断）· `material~` 素材来源（推断）· `remake` 复刻路线 · `flag` 需要复核
- 某一镜的全部细节在 `video/shots/编号.md`（如 `video/shots/07.md`）。
- 「看到的」可以对着截图核实；「推断」是工具和看图模型的判断，依据写在每镜文件的「判断依据」里，两者对不上时以截图为准。
