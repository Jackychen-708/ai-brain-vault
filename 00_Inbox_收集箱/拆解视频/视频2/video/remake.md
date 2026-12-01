---
videomd: 1
part: remake
tokens: 4137
---

## 复刻方案

### 照着做

这条属于「AI 剧情短片」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **写内容**：照原片的 11 段顺序写自己的版本（叙事线在「内容与结构」）
2. **备素材**：跨多镜出场的角色各准备一张设定参考图锁住外观：第一人称持物者、巨型机甲、大禹
3. **AI 生成**：4 次生成（共 28 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
4. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化（或运行 `rea-video plan <拆解目录> --rewrite-prompts` 自动重写进 `remake/prompts.json`）
5. **配音**：原片是 TTS 配音；自己录或用 TTS 配；7 句台词和每句的语速在「声音」的脚本表；语气照「表演与情绪」
6. **剪辑**：按分镜表的顺序和时长剪，原片 14 个镜头、平均 2.0 秒一刀；10 处转场在「剪辑」
7. **字幕和花字**：字幕导入 `packaging/subtitles.srt` 换成自己的话，样式：白字、黑描边；时间和样式在「剪辑包装层」
8. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

**AI 视频 14 镜 → 4 个生成单元、4 次 MiniMax H3 / H3 Max 调用**

### 生成单元

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#3 | 0.0–8.0s | 生成 9s，剪到 8.0s | 参考图 |
| G2 | #4–#7 | 8.0–13.7s | 5.6s | 参考图 |
| G3 | #8–#10 | 13.7–20.8s | 生成 8s，剪到 7.1s | 参考图 |
| G4 | #11–#14 | 20.8–27.8s | 生成 8s，剪到 7.0s | 参考图 |

**这样分段的原因**

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间
- 包装层：生成镜头上的字幕、文字标注属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

**先做的图（14 张）**

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（兼作后续镜头角色基准图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 第一人称持物者 外观服饰）；`shots/shot_002_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 第一人称持物者 外观服饰）；`shots/shot_003_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 第一人称持物者 外观服饰）；`shots/shot_007_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot007.png` |
| #8 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 第一人称持物者 外观服饰）；`shots/shot_008_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 第一人称持物者 外观服饰）；`shots/shot_009_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #11 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_011_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 第一人称持物者 外观服饰）；`shots/shot_013_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot013.png` |
| #14 | 首帧图 | 图生图 / 多图参考生图（锁角色外观） | 镜头 #1 生成的首帧基准图（锁 第一人称持物者 外观服饰）；`shots/shot_014_first.jpg`（原片首帧：对照本镜景别与构图） | `remake/redrawn/shot014.png` |

- **#1 首帧图（文生图（兼作后续镜头角色基准图））**
  - 图片提示词：低机位的第一人称视角沿现代厂区通道看向反光钢板，随后金白亮线覆盖画面。
- **#2 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：闪白后落到深色城市街面，手撑裂纹地面，金属杆入画，楼之间出现巨型装甲体。
- **#3 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：手举杆抬头仰看机甲，建筑线条剧烈倾斜，字幕出现 Q235B。
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：金光中出现带卷纹的金色长棍，镜头快速横移。
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：红披风、金甲的孙悟空造型人物在宫殿式背景中出现。
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：金色逆光下俯看开阔宫殿广场，前景板材由下进入。
- **#7 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：双手举起深色方板，板面遮住广场中央，随后景物虚化换场。
- **#8 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：灰蓝巨浪撞向挡板，镜头横移到古装人群，左侧出竖排「大禹」。
- **#9 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：视线转回扶着挡板的双手，浪头数次升高，末尾压暗。
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：黑场后出现科幻舱窗，窗外是正对镜头的方形金属板。
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：舱窗外板面中心先亮起白光，接着出现橙色火团。
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：火团仍在舱窗外，视线开始快速转向舱内。
- **#13 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：舱内男子睁眼张口，前景双手攥住他肩颈附近的衣料，随后暗化虚焦。
- **#14 首帧图（图生图 / 多图参考生图（锁角色外观））**
  - 图片提示词：保持与镜头 #1 基准图完全一致的人物五官与服装：回到开头的现代通道，双手举起装有琥珀色液体的玻璃瓶，瓶口推近镜头。

**G1 · 镜头 #1–#3 · 8.0s**

- 参考图：原片镜头 #1、#2、#3 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] 低机位的第一人称视角沿现代厂区通道看向反光钢板，随后金白亮线覆盖画面。 (composition: <Picture 1>)
[Shot 2] At 00:02.333, the camera cuts to: 闪白后落到深色城市街面，手撑裂纹地面，金属杆入画，楼之间出现巨型装甲体。 (composition: <Picture 2>)
[Shot 3] At 00:05.100, the camera cuts to: 手举杆抬头仰看机甲，建筑线条剧烈倾斜，字幕出现 Q235B。 (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G2 · 镜头 #4–#7 · 5.6s**

- 参考图：原片镜头 #4、#5、#6、#7 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] 金光中出现带卷纹的金色长棍，镜头快速横移。 (composition: <Picture 1>)
[Shot 2] At 00:00.533, the camera cuts to: 红披风、金甲的孙悟空造型人物在宫殿式背景中出现。 (composition: <Picture 2>)
[Shot 3] At 00:01.633, the camera cuts to: 金色逆光下俯看开阔宫殿广场，前景板材由下进入。 (composition: <Picture 3>)
[Shot 4] At 00:02.200, the camera cuts to: 双手举起深色方板，板面遮住广场中央，随后景物虚化换场。 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G3 · 镜头 #8–#10 · 7.1s**

- 参考图：原片镜头 #8、#9、#10 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] 灰蓝巨浪撞向挡板，镜头横移到古装人群，左侧出竖排「大禹」。 (composition: <Picture 1>)
[Shot 2] At 00:02.800, the camera cuts to: 视线转回扶着挡板的双手，浪头数次升高，末尾压暗。 (composition: <Picture 2>)
[Shot 3] At 00:05.767, the camera cuts to: 黑场后出现科幻舱窗，窗外是正对镜头的方形金属板。 (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**G4 · 镜头 #11–#14 · 7.0s**

- 参考图：原片镜头 #11、#12、#13、#14 的画面（擦掉字幕）
- 表演 #13（看点）：惊愕 · 睁大眼睛，张口（首帧定表情，见「表演与情绪」）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] 舱窗外板面中心先亮起白光，接着出现橙色火团。 (composition: <Picture 1>)
[Shot 2] At 00:00.500, the camera cuts to: 火团仍在舱窗外，视线开始快速转向舱内。 (composition: <Picture 2>)
[Shot 3] At 00:01.233, the camera cuts to: 舱内男子睁眼张口，前景双手攥住他肩颈附近的衣料，随后暗化虚焦。表演：睁大眼睛，张口；上身后缩，肩部衣服被前景双手拉住 (composition: <Picture 3>)
[Shot 4] At 00:03.966, the camera cuts to: 回到开头的现代通道，双手举起装有琥珀色液体的玻璃瓶，瓶口推近镜头。 (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

**MiniMax H3 / H3 Max 的提示词写法**

- **结构**：分字段写：integrated_multimodal_description:（画面和动作）→ overall_soundscape:（环境声和音效，1–4 句）→ non_diegetic_music:（配乐的乐器和速度，1–3 句，没有写 N/A）。两个声音字段不要留空，留空容易出多余的人声
- **语言**：提示词用英文；台词和画面文字保留原语言
- **长度**：7000 字符以内
- **多镜头和时间**：「[Shot 1] …」不带时间；后面的镜头写「[Shot 2] At 00:03.500, the camera cuts to...」，用单个递增的时间点，不用时间段。叠化和淡入淡出只在需要时写
- **参考素材怎么指代**：标记 <Subject N>、<Picture N>、<Video N>、<Audio N>；参考生成的提示词分六段：subject_definitions、summary、retention_analysis、detailed_description、overall_soundscape、non_diegetic_music，并标明保留程度（fully_preserved / partially_preserved / attribute_transfer / weak_reference）。托管 API 也收白话写法（"following the motion in reference video 1"）
- **台词和声音**：说话人编号 (S1)、(S2)，台词放在 <d>[English] I get off at the next station.</d> 里，语气和动作写在标签外；旁白写 "says in an off-screen voiceover" 并说明嘴闭着。英文双引号在这里表示画面上的文字，不是台词。台词里不要用省略号
- **不想要的内容**：没有负面字段；列禁止项会把这些概念带进画面，用正面描述
- **运镜**：自然语言
- **首帧 / 首尾帧模式下写什么**：第一行写对齐句，再空一行：图生视频 "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced."；首尾帧把 <Picture N> 对到具体秒数。帧模式和参考模式不能混用
- **帧图和参考图**：图片边长 256–5760 px，宽高比 0.4–2.5，30 MB 以内；参考最多 9 图、3 段视频（共 15 秒）、3 段音频
- **自动改写**：只有 H3 Max 有 prompt_expansion_mode（disabled / balanced / quality），要精确控制就设 disabled
- **注意**：
  - 带音频参考时容易说错人，把台词绑到看得见的动作上

### 表演与情绪

情绪写进提示词时用看得见的表情和动作，不写「开心」「难过」这类词，幅度宁小勿大（强情绪词容易出面具脸、假笑）；首帧图先把表情做到位；有台词的镜头先做有语气的配音，再让画面跟着声音演。AI 生成的镜头，下面的「表情」「动作」已经写进生成单元的提示词。

| 镜头 | 谁 | 情绪（强度） | 表情 | 动作 / 变化 | 语气 | 复刻怎么做 |
|---|---|---|---|---|---|---|
| #13 | 舱内男子 | 惊愕 ★看点 | 睁大眼睛，张口 | 上身后缩，肩部衣服被前景双手拉住 | — | 首帧定表情 |

- **首帧定表情**：首帧图里先把表情做到位，提示词只写动作和变化
