**交付清单**：A 版 Runway 提示词（文生视频稿＋图生视频稿）；B 版内部工具中立提示词（中/英）＋待填槽位；两版共用镜头卡、8 秒节拍表；条件拆段方案。不附图片提示词、分镜总表、人物小传、声音设计。

**已确认**【已确认】：雨夜天台｜穿黄雨衣的女孩回头｜镜头从背影缓慢推近到面部特写｜8 秒。
**补齐默认**【AI 代定，可改】：写实电影实拍质感｜16:9｜单镜一镜到底｜兜帽戴起＋深色及肩湿发｜冷青环境光＋暖黄轮廓光｜右肩回头｜各节拍秒数。

---

## 镜头卡 SHOT-001（两版共用，单镜 8.0s）

- **视频主体**：一个女孩，独自站在雨夜天台，穿亮黄色连帽雨衣
- **人物外观** `CHAR-001@V1`：亮黄色连帽雨衣、兜帽戴起、深色及肩湿发贴颊、无配饰
- **人物动作**：背对镜头面向天台外 → 轻轻停顿、缓慢转头并微转右肩、越过右肩回头看向镜头 → 保持回望、目光锁定镜头
- **环境动态**：持续落雨、帽檐与肩头滴水、雨衣下摆和湿发被微风轻掀、积水涟漪与倒影、远处城市灯火散景
- **镜头运动**：从她正后方平视起幅，机位平稳缓慢前推（slow dolly push-in），中远景背影 → 面部特写
- **景别/角度**：中远景 → 中近景 → 面部特写；平视，机位在女孩正后方
- **运镜速度**：缓慢、匀速推近 0–7.0s，7.0–8.0s 柔和减速停稳；单一主导运镜
- **光线变化**：冷青蓝雨夜环境光为主，暖黄灯光作轮廓光与背景光斑；回头后暖光扫过脸侧；光向与色温全程稳定
- **氛围**：冷湿、安静、亲密、略带悬疑
- **镜头时长**：8.0s（单镜）
- **起始状态**：中远景背影，女孩居中，背对镜头面向矮墙与远处灯火；脚下湿地面反光，雨已在下
- **结束状态**：面部特写，她脸转向镜头、眼睛直视镜头，雨珠挂在脸颊与帽檐；背景城市灯火化为冷青/暖黄散景
- **视觉风格**：写实电影实拍质感，35mm 胶片感、浅景深、柔和散景、自然颗粒、冷青＋暖黄对比
- **衔接**：单镜独立生成，无下一镜；结束帧可作后续镜头的起始参考
- **连续性锁点**：`CHAR-001@V1（亮黄色连帽雨衣·兜帽戴起·深色及肩湿发）｜LOC-001（湿混凝土地面·积水倒影·天台矮墙·远处虚化城市灯火）｜方向：背对镜头→越过右肩回头｜光：冷青环境光＋暖黄轮廓光｜一镜到底`

### 8 秒节拍（两版共用，合计 8.0s）

| 时间 | 动作 | 运镜 |
|---|---|---|
| 0.0–1.5s | 背影建立：女孩背对镜头，雨落下、积水反光 | 镜头从正后方缓慢起推 |
| 1.5–3.5s | 停顿 → 缓慢转头并微转右肩 → 越过右肩回望镜头 | 匀速推近至中近景 |
| 3.5–7.0s | 脸转向镜头，目光锁定，雨珠沿脸颊滑落 | 继续缓慢推近至面部特写 |
| 7.0–8.0s | 保持注视，表情平静专注 | 柔和减速，停稳并保持 |

---

## A 版｜Runway（英文自然语言，文生视频）

**轻量工具档案**
- **版本/模式**：未指定；不绑定具体模型版本，以你账号当前可用的模型与界面为准。
- **依据**：Runway 官方帮助中心公开指南（Text to Video Prompting Guide、Image to Video Prompting Guide、Gen-4 Video Prompting Guide、Camera Terms）与 Runway 资源文章《AI camera prompts》（2026-08-21）；核对日期 2026-12-26。以下是公开文档的通用写法，不是你账号里具体版本的硬性规格。
- **Prompt 形式**：自然语言完整句；按官方结构 `[Camera] shot of [subject] [action] in [environment]. [Supporting descriptions]` 起句，再按主体运动 / 镜头运动 / 环境运动 / 风格分层。
- **负面措辞**：官方 Gen-4 视频指南指出负面措辞不受支持、可能产生反效果 → A 版只写正向句，不附负面词表；较新模型是否提供单独排除字段，以当前文档和界面为准。
- **未写死任何数值参数**：运动强度、种子、分辨率上限等均未出现；时长、画幅、参考图由界面选项决定。

**Prompt（英文，直接粘贴）**

```text
An 8-second continuous shot. A medium-wide, eye-level back-view shot of a girl in a bright yellow hooded raincoat standing on a rain-soaked rooftop at night, facing the low parapet and the distant city lights. The camera begins directly behind her and starts a slow dolly push-in, moving smoothly and steadily toward her over seven seconds. After about a second and a half, she slowly turns her head and shoulders to her right and looks back over her right shoulder toward the camera, wet strands of dark hair sliding across her cheek; the camera keeps pushing in steadily to a medium close-up as she turns. The push-in continues to a close-up of her face, easing to a gentle stop and holding on her eyes in the final second. Continuous rain falls in visible backlit streaks, beads on the yellow raincoat and drips from the hood; puddles ripple and reflect cool teal city lights and warm amber practical lights; a light wind lifts the coat hem and loose hair. In the close-up her face is turned to the lens and her eyes lock onto it, calm and intent, rain running down her skin, the city lights behind her dissolving into soft bokeh. Live-action footage, 35mm film look, shallow depth of field, natural film grain, cool teal-and-amber palette, realistic wet fabric and rain, quiet and intimate mood. The shot remains one continuous take with smooth, steady camera movement; the yellow raincoat, hood, dark wet hair, rooftop, and lighting stay consistent from first frame to last.
```

**界面与模式核对（不写进 Prompt）**
- **时长**：先确认当前模型是否有 8 秒档；有就选 8 秒。Prompt 里的 "8-second" 只强化语义，不能代替时长设置。
- **画幅**：未指定，本稿假设 16:9，在界面选择。若做 9:16 竖屏，起始背影景别略放宽，避免推近后脸部顶满画面。
- **运镜**：Prompt 已写 `slow dolly push-in`；若界面另有独立相机/运镜控制，只保留一处作为准（面板留默认），避免提示词与面板双重指令。
- **连续性**：不写 "no cuts / don't change color" 这类否定句；用正向句锁定（上面段落末尾已包含）。若你用的模型官方文档明确支持独立 negative 字段，再另加禁用项，本稿不假定。
- **若用图生视频/首帧/参考图**：用下面这版运动稿；官方图生视频指南建议文本重点写运动，外貌由参考图承担。

**图生视频/首帧版 Prompt（英文）**

```text
Starting from the reference image: the camera begins directly behind her and performs a slow dolly push-in, moving smoothly and steadily toward her over seven seconds. After about a second and a half, she slowly turns her head and shoulders to her right and looks back over her right shoulder toward the camera, wet strands of dark hair sliding across her cheek; the camera keeps pushing in steadily to a medium close-up as she turns. The push-in continues to a close-up of her face, easing to a gentle stop and holding on her eyes in the final second. Continuous rain falls in backlit streaks, drops bead on the hood and shoulders and drip from the brim, puddles ripple, and a light wind moves the coat hem and loose strands of hair. In the close-up her face is turned to the lens and her eyes lock onto it, calm and intent, rain on her skin, the city lights behind her dissolving into soft bokeh. Live-action footage, 35mm film look, shallow depth of field, cool teal-and-amber palette, quiet and intimate mood. One continuous 8-second take with smooth, steady camera movement; the yellow raincoat, hood, dark wet hair, rooftop, lighting, and rain stay consistent.
```

**若当前模型没有 8 秒档**：用文末「4.0s + 4.0s 拆段」方案。若改用界面可用的更长档位一次生成再剪到 8.0s，请确认 7 秒前完成推近、最后至少留 1 秒停稳。

---

## B 版｜公司内部自研视频生成器（工具中立＋待填槽位）

**状态**：我没有该工具的任何文档，无法核实它的输入格式（自然语言整段／短语标签／结构化字段／时间轴）、单次时长上限、画幅、参考图/首尾帧、运镜控制、负面词字段和输出规格。以下不编造任何内部参数名、语法或上限；先给可直接使用的中立稿，再列需要你补充的槽位。

**中立提示词（中文，若它接受自然语言整段可直接粘贴）**

```text
8 秒单镜头，写实电影实拍质感，一镜到底。雨夜的城市天台：混凝土地面湿透，积水反射冷青色夜景光与远处暖黄色灯光；天台边缘有一道矮墙，远处城市灯火虚化成柔和散景。一个女孩背对镜头站在画面中央，面向矮墙与灯火；她穿亮黄色连帽雨衣，兜帽戴起，深色及肩湿发。起始：中远景背影，平视机位在她正后方，雨正在下。0–1.5 秒：镜头开始平稳、缓慢、匀速向前推近；雨丝在灯光中可见，雨滴打在雨衣兜帽与肩头，帽檐滴水，微风掀起雨衣下摆和几缕湿发，地面积水泛起涟漪。1.5–3.5 秒：她轻轻停顿，随后缓慢转头并微转右肩，越过右肩回头看向镜头，湿发随转头扫过脸颊；镜头保持匀速推近到中近景。3.5–7.0 秒：镜头继续平稳缓慢推近到她的面部特写，她的脸转向镜头、目光落在镜头上，表情平静而专注，雨水沿脸颊滑落；背景城市灯火化为冷青与暖黄散景，暖光轻扫过她的脸侧。7.0–8.0 秒：镜头柔和减速并停稳在面部特写，她保持注视，雨继续落下。全程保持同一个女孩、同一件亮黄色连帽雨衣、兜帽戴起、同样的深色湿发、同一天台与同一光线方向；雨衣黄色始终鲜亮，推近平滑稳定，整段为一个连续镜头。
```

**English neutral version（若内部工具对英文更稳）**

```text
An 8-second single continuous shot, cinematic live-action realism. A rain-soaked city rooftop at night: wet concrete, puddles reflecting cool teal city lights and distant warm amber lights, a low parapet along the edge, the skyline blurred into soft bokeh. A girl stands in the center with her back to the camera, facing the parapet and the lights, wearing a bright yellow hooded raincoat with the hood up and dark shoulder-length hair wet from the rain. Start: medium-wide back view, eye-level camera directly behind her, rain falling. 0–1.5s: the camera begins a smooth, slow, steady push-in; rain falls in visible backlit streaks, drops bead on the hood and shoulders and drip from the brim, a light wind lifts the coat hem and loose wet hair, puddles ripple. 1.5–3.5s: she pauses, then slowly turns her head and shoulders to her right and looks back over her right shoulder toward the camera, wet hair sliding across her cheek, while the camera keeps pushing in steadily to a medium close-up. 3.5–7.0s: the camera continues smoothly and slowly to a close-up of her face; her face turns to the lens, her eyes settle on it, calm and intent, rain running down her cheek; the city lights dissolve into cool teal and warm amber bokeh, warm light brushing the side of her face. 7.0–8.0s: the push-in eases to a gentle stop and holds on the close-up as she keeps looking into the lens, rain continuing. Keep the same girl, the same bright yellow hooded raincoat, the same dark wet hair, the same rooftop and lighting direction throughout; the yellow raincoat stays vivid; smooth, steady camera movement; one continuous 8-second take.
```

**若工具需要分字段或按时间段输入**：用上面「8 秒节拍」逐段映射（起始状态 → 动作 → 镜头 → 结束状态），字段名以实际文档为准；不要假定它支持多段一次生成、首尾帧或原生音频。

**待你补充/核对的槽位清单**

| # | 槽位 | 用来决定什么 |
|---|---|---|
| ① | 输入模式：文生视频 / 图生视频 / 首尾帧 / 参考图？参考图几张、用途？ | 用整稿还是运动稿；人物与场景锚点靠文字还是参考图 |
| ② | Prompt 形式：自然语言整段 / 短语标签 / 结构化字段（请给字段名）/ 时间轴分段？ | 是否需要把中立稿重排成字段或分段 |
| ③ | 时长：单次能否 8 秒？可选档位与上限？能否续接？ | 8 秒一次生成，还是拆成 4.0s＋4.0s |
| ④ | 画幅/分辨率/帧率：可选值？ | 本稿假设 16:9；竖屏需重新调起始景别 |
| ⑤ | 运镜控制：自然语言 / 独立相机参数或预设运镜词？ | 推近写进提示词还是填面板，避免双重指令 |
| ⑥ | 负面/排除：有无独立字段？ | 有则填入下方候选负面词，无则只用正向描述 |
| ⑦ | 音频与输出：是否生成原生音频？格式、单次时长上限？ | 决定后期是否补声、如何交付 |
| ⑧ | 限制：人物写实/审核规则/并发或其他已知限制？ | 避免提示词通过但任务被拦 |

**若槽位⑥确认有独立负面字段，可填（没有就忽略）**

- 中文：换脸、换装、雨衣变色或消失、多余手指、肢体扭曲、镜头跳切、镜头急推、雨停、清晰可读的文字、水印、风格漂移、过曝。
- English: face change, outfit change, raincoat color change, extra fingers, warped limbs, jump cut, fast zoom, rain stopping, readable text, watermark, style drift, overexposure.

**拿到任意一项实证**（文档链接/PDF、界面截图、字段列表、一条已知可用的示例 prompt），我就能把这份中立稿重排成该工具的真实格式，镜头设计不变。

---

## 仅当 8 秒不能一次生成：4.0s + 4.0s 拆段（A、B 通用）

- **第一段（4.0s）**：0–1.5s 建立背影并起推 → 1.5–3.5s 回头 → 3.5–4.0s 已回望镜头、镜头到中近景；结束状态＝她越过右肩看向镜头的中近景。
- **第二段（4.0s）**：起始状态＝第一段结束帧（同一中近景、同一天台、同一雨向与光向）→ 0–3.0s 继续缓慢推近至面部特写 → 3.0–4.0s 柔和减速停稳并保持注视。
- 两段合计 8.0s。接缝处用同一锁点：亮黄色连帽雨衣、兜帽戴起、深色及肩湿发、冷青环境光＋暖黄轮廓光、雨持续下落。若工具支持首尾帧/参考图，第二段以第一段结束帧作起始参考。
