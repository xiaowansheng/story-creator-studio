**交付清单**：A 版 Runway 提示词 + B 版内部自研工具中立提示词（含待核对槽位）。不附分镜、图片提示词或剧本。

- **已确认（来自你的原句）**：雨夜天台；穿黄雨衣的女孩；回头；镜头从背影缓慢推近到面部特写；8 秒。
- **AI 代定（可改）**：亮黄色连帽雨衣、兜帽戴起、深色湿发；右肩回头并带上半身转向镜头；持续大雨、天台积水反光、远处城市灯；冷青夜色 + 暖黄侧光；写实电影感、浅景深；16:9；最后 1 秒停稳；表情克制。

### 共用镜头底稿｜SHOT-001｜8.0s

| 字段 | 设定 |
|---|---|
| 视频主体 | 一名穿黄色雨衣的女孩，独自站在雨夜天台上（CHAR-001） |
| 人物外观 | 亮黄色连帽雨衣，兜帽戴起；深色湿发，几缕贴在额角（CHAR-001@V1） |
| 人物动作 | 背对镜头静立 → 2.0–5.0s 头部与上半身从右肩缓慢转向镜头并看向镜头 → 5.0–8.0s 面部对镜头，直视，表情克制 |
| 环境动态 | 持续大雨；雨点打在雨衣与积水上；远处城市灯光在积水里反光；风掀动雨衣下摆与湿发 |
| 镜头运动 | 从女孩正后方中全景起步，朝她平稳前推（push-in）至面部特写；最后 1 秒减速停稳 |
| 景别/角度 | 中全景背影 → 中近景 → 面部特写；平视 |
| 运镜速度 | 全程缓慢、匀速；仅结尾 1 秒缓停，无突然加速 |
| 光线变化 | 冷青蓝雨夜环境光；暖黄城市侧光在她回头后逐渐落到脸上；黄雨衣与积水保持反光 |
| 氛围 | 冷湿、孤立、悬疑；表演克制 |
| 时长 | 8.0s，单镜连续（合计 8.0s = 目标 8.0s） |
| 起始状态 | 0.0s：中全景背影，女孩居中，穿亮黄雨衣背对镜头站在湿地上，城市灯与积水反光入画，镜头开始极慢前推 |
| 结束状态 | 8.0s：面部特写，女孩直视镜头，雨丝与虚化城市灯作前后景，暖黄侧光落在脸上，镜头停稳 |
| 视觉风格 | 写实电影感（cinematic live-action），浅景深，冷青/暖黄对比，16:9（AI 代定） |

- **衔接**：单镜交付，无下一镜；若后续接镜，用视线匹配硬切。
- **连续性锁点**：`CHAR-001@V1（亮黄雨衣/兜帽/深色湿发）｜LOC-001（雨夜天台/积水反光/远处城市灯）｜OBJ：无｜方向：背对镜头→右肩回头｜光：冷青环境光 + 暖黄侧光`
- **避免（人工验收或支持负面词时用）**：换脸、换装、雨衣变色/消失、兜帽脱落、切镜、镜头抖动、突然加速变焦、多余人物、五官或肢体扭曲、雨停、文字、水印、风格漂移。

### A 版｜Runway（自然语言，主推文生视频）

**模型与 8 秒核对（查阅日期：2026-12-26，Runway 官方帮助中心）**

- 你只说了“Runway”，未指定模型/版本。官方文档显示：**Gen-4.5** 的 Text to Video 与 Image to Video 均支持 **2–10 秒**，因此用 Gen-4.5 时 8 秒可直接设；**Gen-4 / Gen-4 Turbo** 仅支持 **5 秒或 10 秒**，且必须上传输入图。
- 若你实际使用 Gen-4 / Gen-4 Turbo：不能直接选 8 秒；可改用 Gen-4.5（选 8 秒），或用下方图生视频版生成 10 秒并在提示词末尾加一句 `Complete the push-in by about eight seconds, then hold the close-up on her face and the falling rain through the end.`，后期裁到 8 秒。其他模型/版本我未核对，以当前界面为准。
- 官方提示写法：文生视频用自然语言写清“画面 + 运动”，图生视频重点写“运动”；使用正面表述（Gen-4 指南明确负面措辞不受支持，因此 A 版不单列负面词）；`push in` 是官方镜头词表中的现成用法。Gen-4.5 文生视频官方表格目前仅列 16:9；图生视频可选与输入图匹配的画幅（16:9、9:16、1:1、4:3、3:4、21:9）。

**A-1｜文生视频（Text to Video）Prompt（EN，复制即用）**

```text
A medium-wide shot from behind shows a girl in a bright yellow hooded raincoat standing alone on a rain-soaked rooftop at night, with city lights glowing beyond the roof edge. She faces away from the camera. The camera slowly pushes in toward her as she turns her head and shoulders over her right shoulder and looks back at the lens. The camera keeps moving in a smooth, steady push-in until her face fills the frame in a close-up, her eyes locked on the camera. One unbroken take with continuous heavy rain, shimmering reflections on the wet rooftop, wind moving the raincoat hem and loose strands of dark hair, cool blue night ambience, and warm amber city light falling across her face. Cinematic live-action style, shallow depth of field, the same girl and the same yellow raincoat throughout.
```

**A-2｜可选时间戳补充（只用于加强 8 秒节奏；不加也能生成）**

官方说明时间戳只能粗略控制顺序，与上面的自然语言段落一起粘贴使用：

```text
[00:00-00:02] Back view; she faces away from the camera as the camera begins a slow push-in.
[00:02-00:05] She turns her head and shoulders over her right shoulder toward the camera; the push-in continues.
[00:05-00:08] Close-up on her face; she looks directly into the lens as the camera eases to a stop.
```

**A-3｜图生视频（Image to Video）版**

先上传一张符合底稿起始状态的起始帧：女孩背对镜头的中全景、雨夜天台、亮黄雨衣。起始图尽量选清晰静态的背影，避免强烈运动模糊或大幅度回头姿态（官方图生视频指南指出，图中的运动暗示会干扰生成方向）。然后粘贴：

```text
The camera slowly pushes in from behind the subject as she turns her head and shoulders over her right shoulder and looks back into the lens. The push-in continues smoothly and steadily until her face is framed in a close-up, her eyes locked on the camera, then eases to a stop. Continuous heavy rain, wind moving the raincoat hem and loose strands of dark hair, and shimmering reflections on the wet rooftop. One unbroken take; keep the subject, the yellow raincoat, and the rainy rooftop consistent with the input image.
```

**A 版设置与迭代**

- **时长**：8 秒（仅 Gen-4.5 可直接设；Gen-4 / Gen-4 Turbo 见上）。
- **画幅**：16:9（AI 代定；Gen-4.5 文生视频当前仅列 16:9，图生视频随输入图）。
- **负面词**：不写负面词，用正面句约束（`One unbroken take`、`the same girl and the same yellow raincoat throughout`）；Gen-4 指南明确负面措辞不受支持，其他模型/版本若界面有单独负面词字段，再按实际情况决定是否填写。
- **迭代**：先按主提示生成，再按官方建议一次只调一个元素（如回头幅度、停稳时机）。

**依据（2026-12-26 核对）**：[Creating with Gen-4.5](https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5)、[Creating with Gen-4 Video](https://help.runwayml.com/hc/en-us/articles/37327109429011-Creating-with-Gen-4-Video)、[Gen-4 Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide)、[Text to Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/42460036199443-Text-to-Video-Prompting-Guide)、[Image to Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide)、[Camera Terms, Prompts, & Examples](https://help.runwayml.com/hc/en-us/articles/46749315925395-Camera-Terms-Prompts-Examples)。

### B 版｜公司内部自研视频生成器（未提供文档）

**状态**：我没有该工具的文档、界面截图或成功样例，无法核实它的输入模式、prompt 格式、时长档位、画幅、运镜字段、参考图/首尾帧、负面词或音频能力。下面只给工具中立的中文提示词和待核对槽位，不含任何自造参数名、专属语法、上限或版本假设。

**B-1｜通用 Prompt（中文，复制即用）**

```text
雨夜天台，一个穿亮黄色连帽雨衣的女孩背对镜头站在湿漉漉的地面上，远处城市灯光映在积水里。开场是她的背影中全景。她缓慢地从右肩回头，把脸转向镜头；与此同时，镜头从她背后平稳、缓慢地向前推近，由中景到近景，最终推成面部特写并停稳，她直视镜头。全程持续大雨，雨点打在雨衣和地面上，风掀动雨衣下摆和几缕湿发，积水反射城市灯光；冷青蓝夜色中，暖黄侧光随着她回头逐渐照亮她的脸。写实电影感，浅景深，8 秒单镜连续，一镜到底；女孩、亮黄色连帽雨衣、兜帽、深色湿发、雨夜天台和光线方向全程保持一致。前 2 秒以背影为主，镜头缓慢起推；2 至 5 秒回头，推近继续；5 至 8 秒推成面部特写并停稳。
```

**B-2｜负面/避免（条件使用）**

仅当该工具确实有单独的负面词字段时填入；没有该字段就把这行当作人工验收清单，不要假设它支持：

```text
换脸，换装，雨衣变色或消失，兜帽脱落，切镜，跳切，镜头抖动，突然变焦，多余人物，五官扭曲，多余肢体，雨停，文字，水印，风格漂移
```

**B-3｜需你补充的工具档案槽位（全部需核对）**

- **输入模式与 prompt 形式**：文生视频 / 图生视频 / 首尾帧 / 参考图？prompt 是自然语言段落、短语标签、JSON 还是表单字段？中文可用吗，还是需要英文？
- **时长**：是否支持 8 秒？支持哪些档位或范围？若只有 5/6/10 秒等档位，是拆两段（背影建立 → 回头特写）还是生成后裁切？
- **画幅/输出规格**：16:9 是否支持？分辨率、帧率、输出格式？
- **运镜控制**：用自然语言写“缓慢推近”是否生效，还是有独立运镜/运动强度字段？字段名是什么？
- **参考图/一致性**：是否支持起始帧、角色参考或风格参考？支持几张、分别做什么？是否提供固定种子？
- **负面词**：是否有单独字段？
- **音频**：是否原生生成雨声/环境声，或支持音频输入？（仅当需要声音时核对）
- **已知限制**：单次时长上限、单镜/单主体限制、文字或水印限制、审核规则等。

拿到该工具文档、界面截图或一条成功样例后，我可以按它的真实字段重排 B 版，动作、运镜和连续性设计不变。
