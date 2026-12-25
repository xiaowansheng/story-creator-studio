# 15 秒 3D 动画分镜｜雨夜霓虹巷·屋顶夺芯

**本次交付清单**：15.0s 3D 动画分镜（镜头表 + 5 张镜头卡）+ 连续性锁点 + 逐镜中英视频提示词 + 15s 整段中英总提示词 + 负面词。
**不附**：剧本、小说、人物小传、世界观、图片提示词、完整声音设计或后期方案。

## 0. 制作口径（先锁定，可直接改）

- **规格**【已确认】：15.0s，3D 动画，雨夜霓虹巷，女黑客从屋顶跃下抢走芯片。
- **结构**【AI 代定】：5 镜，`3.0 + 3.0 + 3.0 + 3.5 + 2.5 = 15.0s`。
- **画幅/帧率**【暂定】：16:9，24fps；如平台为竖屏或不同帧率，按工具实际能力调整并重排构图。
- **视觉风格**【AI 代定】：高精度风格化写实 3D 动画；湿面 PBR 材质、体积雨雾、电影运动模糊、浅景深；冷青黑雨夜为基底，青色与品红霓虹为环境色，琥珀金芯片为唯一暖色主光；所有招牌为抽象霓虹图形，无可读文字。
- **最小视觉锚点**（外观、买家、道具与场景细节均为【AI 代定】，只锁定跨镜一致性，可随时替换）：
  - `CHAR-001@V1` 女黑客：20 多岁东亚女性，精瘦敏捷；湿银白短发、左鬓青色发夹、黑色短款高领机能雨衣（品红内衬）、深色工装裤、黑短靴、左腕青色发光终端、右胯小黑斜挎包。**不可变锚点**：湿银短发、左鬓青色发夹、黑雨衣、左腕青色终端。
  - `CHAR-002@V1` 芯片买家：中年壮硕男性，灰寸头、深灰长风衣、黑手套，脸部多在雨棚阴影里。
  - `OBJ-001` 芯片：拇指大小琥珀金透明芯片，内部细密电路发光，无文字。
  - `OBJ-002` 银盒：掌心大小拉丝银翻盖硬盒，黑色海绵内衬，无标识。
  - `LOC-001` 雨夜霓虹巷：湿沥青与积水倒影；画面左侧为高楼屋顶檐口，右侧为湿雨棚（买家在棚下），更右为黑铁消防梯与平台；巷中有蒸汽口；左后青霓虹、右侧品红霓虹，无可读文字。
- **屏幕方向/轴线**【AI 代定】：机位始终在巷子南侧（观众侧）；女黑客始终由左→右（SHOT-002/003 同时向下，SHOT-004/005 转向上）；不越轴、不反向。
- **工具口径**：未指定具体视频生成工具，以下为中英自然语言工具中立提示词，不含任何工具专属参数；时长档位、画幅、参考图/首尾帧、负向词字段、运动强度等按目标工具核对。

## 1. 连续性锁点与 3D 制作前提

| 项目 | 锁定值 | 适用镜头 | 变化点（有动作原因） |
|---|---|---|---|
| 角色外观/服装 | `CHAR-001@V1`：湿银白短发、左鬓青色发夹、黑色短款高领机能雨衣（品红内衬）、深色工装裤、黑短靴、左腕青色发光终端、右胯小黑斜挎包；全程湿透 | SHOT-001–005 | 无换装、无换脸、无发色变化 |
| 第二角色 | `CHAR-002@V1`：买家，灰寸头、深灰长风衣、黑手套，始终在雨棚附近 | SHOT-001、003、004、005 | 无 |
| 关键道具 `OBJ-001` | 琥珀金透明芯片，拇指大小，细电路发光，无文字 | SHOT-001–005 | SHOT-001–002 在银盒内；SHOT-003 的 0.6–1.5s 转入女黑客**右手**；SHOT-004–005 一直在右手 |
| 关键道具 `OBJ-002` | 拉丝银翻盖盒，黑内衬，无标识 | SHOT-001、003、004 | SHOT-001 打开；SHOT-003 被买家合上成空盒；SHOT-004 仍在买家手中 |
| 场景布局 `LOC-001` | 南侧机位；左高屋顶檐口→右湿雨棚（买家棚下）→更右黑铁消防梯平台；积水、蒸汽口、青/品红抽象霓虹 | SHOT-001–005 | 无；空间左右关系固定 |
| 天气/光色 | 持续夜雨；左后青霓虹作冷轮廓，右侧/棚上品红霓虹作环境光，琥珀芯片为唯一暖色主光 | SHOT-001–005 | SHOT-003 芯片被夺后，暖光随右手转移；SHOT-005 琥珀光照亮面部 |
| 屏幕方向 | 女黑客：左→右；SHOT-002/003 向下，SHOT-004/005 转向上；买家先在画面右侧，后落后于画左 | SHOT-001–005 | 不越轴、不反向 |

**3D 绑定/物理前提**：全身 FK/IK 骨架、独立手指（拇指+四指分节）、肩/肘/髋/膝变形骨、雨衣下摆 2–3 节布料骨并参与布料模拟、湿发短链、眉/眼睑/嘴角 BlendShape。无对白，不做逐音素口型。雨衣下摆、头发、斜挎包带运动延迟 2–3 帧；脚底在雨棚/地面/箱顶有接触约束，不滑步、不穿模；水花落地受重力，雨棚下陷后回弹。

**通用负面词（可复制，逐镜可共用）**

```text
换脸，换装，发色变化，发夹消失，雨衣消失或变长，左腕终端消失或换手，芯片变形/变色/消失，银盒变形或出现文字/logo，多余手指，手指穿模，关节反折，脚穿雨棚/地面/箱子，滑步，物品悬空，水花静止，雨停，衣服不湿，买家换脸或换装，人物从右向左逆行，越轴，镜头反向，场景变成白天/干燥街道/其他巷子，霓虹招牌出现可读文字，乱码，字幕，水印，低模塑料感，过曝，风格漂移
```

```text
face change, outfit change, hair color change, missing cyan hair clip, missing or lengthened rain jacket, missing left-wrist terminal or swapped wrist, warped/discolored/vanishing chip, warped case or text/logo on case, extra fingers, fingers clipping, hyperextended joints, feet clipping through awning/ground/crate, foot sliding, floating objects, frozen splashes, rain stopping, dry clothes, buyer face/outfit change, reversed screen direction right-to-left, crossing the axis, reversed camera move, daytime or dry street or different alley, readable neon text, gibberish text, subtitles, watermark, low-poly plastic look, overexposure, style drift
```

## 2. 分镜总表（总时长 15.0s）

| 镜号/场次 | 片内时间 | 时长 | 景别/角度 | 画面与动作（起→过→止） | 运镜（方式+方向+速度+终点） | 光线/氛围 | 声音点（分镜用） | 衔接 |
|---|---|---|---|---|---|---|---|---|
| `SHOT-001` / `SC-001` | 00:00.0–00:03.0 | 3.0s | 高机位远景→中远景，略俯拍 | 左上屋顶檐口，女黑客低蹲按瓦盯右下；镜头下降露出右下棚下买家掀开银盒，琥珀芯片发光；她手指收紧、重心前移 | 从屋顶上方缓慢下降，越过檐口向右前轻推；0–0.8s慢，0.8–2.4s略加速，最后0.4s停稳；落幅左上她、右下买家 | 青霓虹左后轮廓+品红右侧环境光+盒中琥珀上照；斜雨、蒸汽、积水反射；冷湿、危险、霓虹迷离 | 持续雨声、霓虹电流低鸣、盒扣轻响「咔」 | 蓄势→蹬地匹配 → `SHOT-002` |
| `SHOT-002` / `SC-001` | 00:03.0–00:06.0 | 3.0s | 侧面中景，略低机位→落点略俯视 | 她蹬檐向右下方跃出，收腿转髋，雨衣、湿发、包带滞后；前脚掌落右侧雨棚，深屈膝缓冲，水花炸开；单膝低蹲，右手撑棚，看向右下 | 南侧机位向右跟移并随下坠下俯；起跳初0.5s略慢，腾空加速，落地后0.3s急停稳住 | 青色背光勾轮廓，品红环境光，棚沿有下方琥珀反光；雨棚下陷回弹、水花四散 | 蹬瓦声、雨衣猎猎、落地闷响+水花 | 同一雨棚位置，动作匹配 → `SHOT-003` 翻落夺芯 |
| `SHOT-003` / `SC-001` | 00:06.0–00:09.0 | 3.0s | 中近景双人，略低机位，轻微手持感 | 右下买家双手托开银盒；她从左上棚沿翻落，下落中右手钳走芯片；买家合盖夹空；她落地左掌缓冲、右拳护芯片，买家向左扑空；她向右出画 | 略低中近景：0–1.2s轻推近盒子；1.2–2.2s随抢夺短促右摇并轻震；2.2–3.0s停稳在买家与空盒，女孩从右缘出画 | 品红顶光+青轮廓+琥珀中心光；合盖后暖光只从她右手指缝漏出 | 盒盖「啪」合上、手套抓空、落地水花、棚檐滴水 | 向右出画，方向匹配 → `SHOT-004` 继续右冲 |
| `SHOT-004` / `SC-001` | 00:09.0–00:12.5 | 3.5s | 侧面中全景，略低机位；末段上摇 | 她右拳护芯片向右冲刺，踩水；左掌撑矮塑料箱侧身翻越；落地继续冲；买家左后追出两步抓空；她跃起，左手抓黑铁消防梯平台下沿栏杆，双脚蹬墙，右拳仍护芯片 | 南侧同速右跟移；翻箱时轻微下沉回弹；2.7s起随她跃起向右上摇升并减速，停在她左手抓栏、身体上拉 | 抽象霓虹光带从背景掠过积水；右墙平台栏杆受光；琥珀光从右拳指缝漏出 | 踩水奔跑、衣料抖动、蹬箱、手抓铁栏「铛」 | 抓栏上拉 → `SHOT-005` 翻上平台栏杆（动作连续） |
| `SHOT-005` / `SC-001` | 00:12.5–00:15.0 | 2.5s | 中近景，平视略低机位 | 她从平台栏杆外侧翻上，左手撑栏、右拳护芯片；站起垂眼看左下；右手抬到眼前张开，琥珀芯片照亮脸；握拳，左嘴角极轻一挑；背景左下虚焦处买家仰望 | 平台侧面中近景：起幅随翻栏微升；0.6–1.9s极慢前推，1.9–2.5s停稳定格；不环绕、不越轴 | 左后青轮廓+右侧品红环境光+琥珀面部主光；雨夜收束 | 雨声、远处城市低鸣、衣料滴水 | 定格留 0.6s 余韵；如续作，视线左下留钩子 |

**时长核对：3.0 + 3.0 + 3.0 + 3.5 + 2.5 = 15.0s。**

## 3. 逐镜镜头卡与中英提示词

> 五镜统一视觉风格：高精度风格化写实 3D 动画，16:9，24fps，湿面 PBR、体积雨雾、电影运动模糊、浅景深，所有招牌均为无可读文字的抽象霓虹；每镜中英提示词均已完整写入该风格与角色外观。

### SHOT-001｜建立 + 目标揭示｜3.0s（00:00.0–00:03.0）

- **主体/外观/道具**：`CHAR-001@V1` 女黑客（湿银白短发、左鬓青发夹、黑短款高领机能雨衣、左腕青终端、右胯小黑包）；`CHAR-002@V1` 买家（灰寸头、深灰长风衣、黑手套）；`OBJ-001` 琥珀金芯片在 `OBJ-002` 拉丝银翻盖盒内。
- **景别/角度**：高机位远景起，落幅中远景，略俯拍。
- **运镜/速度**：从屋顶上方越过檐口下降并向右前方轻推；慢（0–0.8s）→略加速（0.8–2.4s）→停稳（2.4–3.0s）。
- **起始状态**：画面左上屋顶檐口，女黑客低蹲，右手按湿瓦；右下巷道被檐口遮住，买家未入画。
- **结束状态**：高机位中远景；女黑客在左上蓄势，买家在右下托着打开的银盒，琥珀芯片发光。
- **动作节拍**：0–0.8s 她低伏盯右下、手指收紧；0.8–2.2s 镜头下降露出买家开盒；2.2–3.0s 她重心前移，锁定芯片。
- **光/环境/氛围**：左后青霓虹轮廓，右侧品红环境光，琥珀光自下而上打亮买家手套；斜雨、蒸汽、积水反射；冷湿、压迫、霓虹迷离。
- **衔接/锁点**：蓄势→蹬地 → `SHOT-002`；`CHAR-001@V1`、`CHAR-002@V1`、`OBJ-001/002`、机位南侧、黑客左上→右下。
- **本镜追加负面词**：女黑客站立，盒子提前打开，买家太早抢镜，芯片不发光，上下层人物关系读不清。
- **Additional negative (EN)**: hacker standing, case already open before the reveal, broker appearing too early, chip not glowing, unreadable two-level staging.

**中文提示词**

```text
3秒，高机位远景转中远景，略俯拍，高精度风格化写实3D动画，16:9，24fps，雨夜霓虹巷，湿面PBR、体积雨雾、电影运动模糊、浅景深。起始：画面左上方是高楼屋顶檐口，女黑客（湿银白短发、左鬓青色发夹、黑色短款高领机能雨衣、左腕青色发光终端、右胯小黑斜挎包）低蹲在檐口，右手按着湿瓦，雨珠沿雨衣下摆滴落，左后方青色霓虹勾出轮廓，她盯着画面右下，右下方巷道被檐口遮住。镜头：从屋顶上方缓慢下降，越过檐口并向右前方轻推，0–0.8秒慢，0.8–2.4秒略加速，最后0.4秒停稳；落幅把左上的女黑客与右下的雨棚同框。动作：0–0.8秒她低伏不动，手指在湿瓦上收紧；0.8–2.2秒镜头下降，露出右侧品红霓虹下的湿雨棚，买家（灰寸头、深灰长风衣、黑手套）双手掀开掌心大的拉丝银翻盖盒，黑色内衬里一枚拇指大的琥珀金透明芯片亮起细密电路，暖光照亮他的手套；2.2–3.0秒女黑客重心前移，眼神锁住芯片。环境：持续斜雨、雨棚滴水、巷中蒸汽上升，湿沥青积水反射青与品红霓虹，所有招牌都是无可读文字的抽象霓虹。结束：高机位中远景，女黑客在画面左上蓄势，买家在右下托着打开的银盒，琥珀芯片是画面唯一暖光点。保持人物外观、服装与道具一致，不越轴，无字幕、无水印、无可读文字。
```

**English prompt**

```text
3-second high-angle wide shot easing into a medium-wide, slightly top-down, high-end stylized photoreal 3D animation, 16:9, 24fps, rainy neon alley at night, wet PBR surfaces, volumetric rain and steam, cinematic motion blur, shallow depth of field. Start: the upper-left of frame is a high rooftop ledge; the female hacker (wet short silver-white hair, cyan hair clip at her left temple, black cropped high-collar techwear rain jacket, glowing cyan terminal on her left wrist, small black crossbody bag at her right hip) crouches low with her right hand braced on wet tiles, rain dripping from her jacket hem, cyan neon rimming her from behind-left as she stares down-right; the alley below is hidden by the ledge. Camera: from above the roof, it cranks slowly down past the ledge and eases forward-right, slow for 0–0.8s, slightly faster from 0.8–2.4s, settling for the final 0.4s, ending with the hacker upper-left and the awning lower-right in one frame. Action: 0–0.8s she stays low and still, her fingers tightening on the wet tiles; 0.8–2.2s, as the camera descends, the wet awning under magenta neon is revealed lower-right, where the broker (heavy-set, grey buzz cut, dark grey trench coat, black gloves) opens a palm-sized brushed-silver hinged case with both hands and a thumb-sized translucent amber-gold chip with fine glowing circuitry lights his gloves; 2.2–3.0s the hacker's weight shifts forward, her eyes locking onto the chip. Environment: continuous slanting rain, drips from the awning, steam rising from the alley, puddles reflecting cyan and magenta neon, all signs abstract neon with no readable text. End: high-angle medium-wide, the hacker poised in the upper-left, the broker lower-right holding the open case, the amber chip the only warm light in frame. Keep character design, outfit and props consistent; no axis crossing, no subtitles, watermark or readable text.
```

### SHOT-002｜屋顶跃下｜3.0s（00:03.0–00:06.0）

- **主体/外观/道具**：`CHAR-001@V1` 女黑客（湿银白短发、左鬓青发夹、黑短款高领机能雨衣、左腕青终端、右胯小黑包）；`LOC-001` 左侧屋顶檐口、右侧湿雨棚。
- **景别/角度**：侧面中景，略低机位起，随下坠略俯视。
- **运镜/速度**：南侧机位向右跟移并下俯；起跳初 0.5s 略慢→腾空加速→落地后 0.3s 急停稳住。
- **起始状态**：女黑客蹲在左侧檐口，右脚前掌扣瓦，双手撑地，重心前压，看向右下雨棚。
- **结束状态**：她单膝低蹲在右侧雨棚上，右手撑棚，抬头盯向右下；雨棚水珠仍在滴落。
- **动作节拍**：0–0.6s 下沉蹬地、双手推离；0.6–1.9s 腾空收腿转髋；1.9–2.6s 前脚掌落棚、深屈膝、水花炸开；2.6–3.0s 低蹲稳住、看向右下。
- **光/环境/氛围**：青色霓虹背光勾边，品红环境光，下方琥珀微光反射在棚沿；斜雨、蒸汽、雨棚下陷回弹；冷湿、危险、失重瞬间的紧张感。
- **衔接/锁点**：同一雨棚位置 → `SHOT-003`；`CHAR-001@V1`；行动方向左→右且向下；右脚先落棚，右手撑棚；无换装。
- **本镜追加负面词**：起跳漂浮无蓄力，落地不缓冲，雨棚无下陷回弹，衣摆头发无延迟，向左跳，脚穿雨棚。
- **Additional negative (EN)**: floaty jump without anticipation, no landing compression, static awning with no sag or rebound, coat and hair not lagging, jumping left, feet clipping through the awning.

**中文提示词**

```text
3秒，侧面中景，略低机位，高精度风格化写实3D动画，16:9，24fps，雨夜霓虹巷，湿面PBR、体积雨雾、电影运动模糊、浅景深。起始：女黑客（湿银白短发、左鬓青色发夹、黑色短款高领机能雨衣、左腕青色发光终端、右胯小黑斜挎包）蹲在画面左侧屋顶檐口，右脚前掌扣住湿瓦，双手撑地，重心前压，青色霓虹从背后勾边，她盯着右下方雨棚。动作：0–0.6秒她屈膝下沉，双脚蹬地、双手推离檐口，身体向右下方腾空；0.6–1.9秒她沿斜线跃向右侧雨棚，收腿转髋，左臂向后展开保持平衡，右臂收在胸前，雨衣下摆、湿发和斜挎包带被风雨向后上方拖拽；1.9–2.6秒前脚掌落在画面右侧湿雨棚上，双膝深屈吸收冲击，雨棚下陷后回弹，积水向四周炸开；2.6–3.0秒她保持单膝低蹲，右手撑住棚面，转头看向右下方。镜头：机位在巷子南侧，侧向中景略仰，随她向右同步跟移并逐渐下俯；起跳初0.5秒略慢，腾空中段加速，落地后0.3秒急停稳住；她始终由左向右，不越轴。环境：持续斜雨、蒸汽、雨棚滴水，左侧青霓虹与右侧品红霓虹在湿表面反射，棚沿有下方琥珀色微光。结束：女黑客单膝蹲在右侧雨棚上，右手撑棚，视线锁定右下方，雨棚水珠还在滴落。保持人物外观与服装一致，动作有重量、不漂浮，无字幕、无水印、无可读文字。
```

**English prompt**

```text
3-second side-view medium shot from a slightly low angle, high-end stylized photoreal 3D animation, 16:9, 24fps, rainy neon alley at night, wet PBR surfaces, volumetric rain and steam, cinematic motion blur, shallow depth of field. Start: the female hacker (wet short silver-white hair, cyan hair clip at her left temple, black cropped high-collar techwear rain jacket, glowing cyan terminal on her left wrist, small black crossbody bag at her right hip) crouches on the left rooftop ledge, right forefoot gripping wet tiles, both hands braced, weight leaning forward, cyan neon rimming her from behind as she stares down-right toward the awning. Action: 0–0.6s she sinks into her knees, drives off the ledge with both feet and pushes off with her hands, launching right and down; 0.6–1.9s she arcs diagonally toward the right-side awning, tucking her legs and rotating her hips, left arm sweeping back for balance, right arm guarding her chest, her jacket hem, wet hair and bag strap dragging up and back in the wind and rain; 1.9–2.6s she lands on the balls of both feet on the wet awning, knees bending deep to absorb the impact, the awning sagging then rebounding as water bursts outward; 2.6–3.0s she holds a low one-knee crouch, right hand braced on the awning, head snapping down-right. Camera: from the south side of the alley, a side medium shot starting slightly low, tracking right with her and tilting down as she falls; slightly slow for the first 0.5s, accelerating through the air, stopping hard 0.3s after landing; she keeps moving left to right, no axis crossing. Environment: continuous slanting rain, rising steam, drips from the awning, cyan neon on the left and magenta neon on the right reflecting on wet surfaces, a faint amber glow from below along the awning edge. End: she crouches on one knee on the right-side awning, right hand braced, eyes locked down-right, water still dripping. Keep her appearance and outfit consistent; weighty, grounded motion, no floating; no subtitles, watermark or readable text.
```

### SHOT-003｜翻落夺芯｜3.0s（00:06.0–00:09.0）

- **主体/外观/道具**：`CHAR-001@V1` 女黑客（湿银白短发、左鬓青发夹、黑短款高领机能雨衣、左腕青终端、右胯小黑包）；`CHAR-002@V1` 买家（灰寸头、深灰长风衣、黑手套）；`OBJ-001` 琥珀金芯片从 `OBJ-002` 拉丝银翻盖盒转入女黑客右手。
- **景别/角度**：中近景双人，略低机位，轻微手持感。
- **运镜/速度**：0–1.2s 轻推近盒子→1.2–2.2s 随抢夺短促右摇并轻震→2.2–3.0s 停稳在买家与空盒。
- **起始状态**：买家在画面右侧双手托着打开的银盒，芯片在盒内发光；女黑客尚未入画；前景有雨棚水珠滴落。
- **结束状态**：买家在画面右侧抱着合上的空银盒，身体向左扑空；女黑客已从画面右缘出画，仅在边缘残留一点青色终端光；芯片在女黑客右手。
- **动作节拍**：0–0.6s 买家托稳盒子；0.6–1.5s 女黑客从左上棚沿翻落，右手拇指与食指钳走芯片，买家合盖夹空；1.5–2.3s 她落地左掌缓冲、右拳护芯片，买家向左扑抓空；2.3–3.0s 她蹬地向右出画，买家失衡回身。
- **光/环境/氛围**：品红顶光、青色轮廓、琥珀中心暖光；盒盖合上后暖光只从她右手指缝漏出；棚下滴水、湿地反光；危险、利落、近距离压迫感。
- **衔接/锁点**：向右出画 → `SHOT-004` 继续向右冲刺；`OBJ-001` 在 `SHOT-003` 的 0.6–1.5s 转入女黑客右手，之后不再换手；买家位置右侧，女孩左上入画、右侧出画。
- **本镜追加负面词**：芯片未离开盒子，芯片换到左手，盒盖没扣上，手穿盒子，女孩从右向左跑，买家消失。
- **Additional negative (EN)**: chip staying in the case, chip in the left hand, lid not snapping shut, hands clipping through the case, hacker moving right-to-left, missing broker.

**中文提示词**

```text
3秒，中近景双人，略低机位，轻微手持感，高精度风格化写实3D动画，16:9，24fps，雨夜霓虹巷，湿雨棚下，湿面PBR、体积雨雾、电影运动模糊、浅景深。起始：买家（灰寸头、深灰长风衣、黑手套）在画面右侧双手托着打开的拉丝银翻盖盒，黑色内衬中的琥珀金透明芯片亮着细密电路，品红霓虹从上方照下，前景有雨棚水珠滴落。动作：0–0.6秒买家托稳盒子，芯片暖光映亮他的手套和下半张脸；0.6–1.5秒女黑客（湿银白短发、左鬓青色发夹、黑色短款高领机能雨衣、左腕青色发光终端、右胯小黑斜挎包）从画面左上方的棚沿翻落，下落中右手拇指与食指钳住芯片抽出，买家黑手套猛地合拢却夹空，盒盖“啪”地扣上；1.5–2.3秒她屈膝落在画面中左湿地，左掌撑地缓冲，右拳把芯片按在胸前，买家向左扑抓空，风衣下摆被带起；2.3–3.0秒她蹬地向右冲出画面，买家抱着空盒在画面右侧失衡回身。镜头：中近景略低机位，0–1.2秒轻推近盒子，1.2–2.2秒随抢夺短促向右横摇并轻微震动，2.2–3.0秒停稳在买家与空盒上，女孩从画面右缘出画。光线：品红顶光与青霓虹轮廓交错，琥珀金芯片光是画面中心暖点，盒盖合上后暖光只从她右手指缝漏出。结束：买家在画面右侧抓着合上的空盒，身体向左扑空，女孩已向右出画，右侧边缘残留一点青色终端光。保持芯片从盒子转入女黑客右手、人物与道具一致，无穿模，无字幕、无水印、无可读文字。
```

**English prompt**

```text
3-second medium close two-shot from a slightly low angle with a subtle handheld feel, high-end stylized photoreal 3D animation, 16:9, 24fps, rainy neon alley under a wet awning, wet PBR surfaces, volumetric rain and steam, cinematic motion blur, shallow depth of field. Start: on frame right, the broker (heavy-set, grey buzz cut, dark grey trench coat, black gloves) holds open a palm-sized brushed-silver hinged case in both hands; inside the black foam, a thumb-sized translucent amber-gold chip glows with fine circuitry, magenta neon falls from above, and drips from the awning cross the foreground. Action: 0–0.6s the broker steadies the open case, amber light washing his gloves and lower face; 0.6–1.5s the female hacker (wet short silver-white hair, cyan hair clip at her left temple, black cropped high-collar techwear rain jacket, glowing cyan terminal on her left wrist, small black crossbody bag at her right hip) drops in from the awning edge at upper-left, and mid-fall she pinches the chip out with her right thumb and index finger; the broker's gloved hands clap shut on empty air and the case snaps closed; 1.5–2.3s she lands in a low crouch at center-left, left palm slapping the wet ground for balance, right fist pressing the chip to her chest, while the broker lunges left and grabs nothing, his trench coat flaring; 2.3–3.0s she pushes off and sprints out frame right, the broker stumbling off-balance at frame right with the empty closed case. Camera: medium close-up, slightly low, with a subtle handheld feel; 0–1.2s it eases in toward the case, 1.2–2.2s it whips a short distance right with the snatch and gives a slight shake, 2.2–3.0s it settles on the broker and the closed empty case as the hacker exits right. Lighting: magenta top light and cyan rim cross, the amber chip is the warm center point; once the lid closes, the glow leaks only between her right fingers. End: broker at frame right clutching the closed empty case, off-balance, the hacker gone off right with a trace of cyan terminal glow at the edge. Keep the chip moving from the case into her right hand, keep characters and props consistent, no clipping; no subtitles, watermark or readable text.
```

### SHOT-004｜巷内追逐 + 抢上平台｜3.5s（00:09.0–00:12.5）

- **主体/外观/道具**：`CHAR-001@V1` 女黑客（湿银白短发、左鬓青发夹、黑短款高领机能雨衣、左腕青终端、右胯小黑包）；`CHAR-002@V1` 买家（灰寸头、深灰长风衣、黑手套，远景）；`OBJ-001` 琥珀金芯片在女黑客右拳；`LOC-001` 湿巷、矮塑料箱、右墙黑铁消防梯平台。
- **景别/角度**：侧面中全景，略低机位；末段随上拉转仰视。
- **运镜/速度**：与人物同速向右跟移，翻箱时轻微下沉回弹；2.7s 起随她跃起向右上方摇升并减速，停在她左手抓栏、身体上拉。
- **起始状态**：女黑客已从画面左侧向右冲刺，右拳将芯片按在胸前，左臂摆动，短靴踩起水花；新机位侧跟，延续上一镜向右出画方向。
- **结束状态**：女黑客左手抓住黑铁消防梯平台的下沿栏杆，双脚蹬住砖墙，身体上拉，右拳护住芯片；买家远在左后方。
- **动作节拍**：0–0.9s 踩水加速；0.9–1.9s 左脚踩矮箱、左掌一撑、侧身收腿翻越，右拳护芯片；1.9–2.7s 落地滑半步继续冲，买家左后追出两步抓空；2.7–3.5s 跃起，左手抓住平台下沿栏杆，双脚蹬墙，身体上拉。
- **光/环境/氛围**：抽象霓虹光带从背景越过，积水反射青与品红，右墙平台栏杆受光，琥珀光从右拳指缝漏出；斜雨、蒸汽、速度感；紧迫、利落、危险。
- **衔接/锁点**：抓栏上拉 → `SHOT-005` 从左下翻上平台栏杆，动作连续、不跳步；`CHAR-001@V1` 右拳始终护芯片，左掌撑箱、左手抓栏；买家落后于画左；屏幕方向左→右。
- **本镜追加负面词**：双手抱芯片，芯片掉落或消失，箱子不动不溅水，平台栏杆消失或抓空，脚踩空，向左跑。
- **Additional negative (EN)**: chip held in both hands, chip dropped or vanishing, static crate with no splash, missing or missed landing railing, feet missing the wall, running left.

**中文提示词**

```text
3.5秒，侧面中全景，略低机位，高精度风格化写实3D动画，16:9，24fps，雨夜霓虹巷，湿面PBR、体积雨雾、电影运动模糊、浅景深。起始：新机位侧跟，女黑客（湿银白短发、左鬓青色发夹、黑色短款高领机能雨衣、左腕青色发光终端、右胯小黑斜挎包）已从画面左侧向右冲刺，右拳把琥珀金芯片紧紧按在胸前，左臂前后摆动，短靴踩过积水溅起水花，雨衣下摆向后飘。动作：0–0.9秒她跨过一片积水坑，身体前倾加速；0.9–1.9秒左脚踩上巷中一只矮塑料箱，左掌在箱顶一撑，侧身收腿翻越，右拳始终护住芯片，箱顶积水被手扫开；1.9–2.7秒双脚落地滑出半步继续前冲，背景左侧买家从雨棚下追出两步、伸左手抓空；2.7–3.5秒她冲到画面右侧墙下，屈膝起跳，左手向上抓住黑色铁消防梯平台的下沿栏杆，双脚蹬住砖墙，右拳仍护着芯片，身体向上拉起。镜头：机位在南侧，先与人物同速向右跟移保持侧面中全景，翻箱时轻微下沉回弹，2.7秒起随她起跳向右上方摇升并减速，末帧停在她左手抓栏、身体上拉的上升姿态；她始终由左向右，不越轴。环境：持续斜雨、蒸汽，两侧抽象霓虹招牌从背景流过，积水反射青与品红，右墙平台栏杆被霓虹照亮，琥珀光从右拳指缝漏出。结束：女黑客左手抓住平台下沿栏杆、双脚蹬墙、身体上拉，右拳护住芯片；买家远在左后方。保持人物、服装、道具与屏幕方向一致，无穿模，无字幕、无水印、无可读文字。
```

**English prompt**

```text
3.5-second side-view medium-wide shot from a slightly low angle, high-end stylized photoreal 3D animation, 16:9, 24fps, rainy neon alley at night, wet PBR surfaces, volumetric rain and steam, cinematic motion blur, shallow depth of field. Start: in a new side-tracking setup, the female hacker (wet short silver-white hair, cyan hair clip at her left temple, black cropped high-collar techwear rain jacket, glowing cyan terminal on her left wrist, small black crossbody bag at her right hip) is already sprinting left to right, her right fist pressing the amber-gold chip tight to her chest, left arm pumping, boots splashing through puddles, jacket hem streaming behind. Action: 0–0.9s she splashes across a puddle and accelerates, leaning forward; 0.9–1.9s she plants her left foot on a low plastic crate mid-alley, braces her left palm on top and vaults sideways with legs tucked, right fist still guarding the chip as her hand sweeps water off the crate; 1.9–2.7s she lands, slides half a step, and keeps sprinting, while the broker in the left background runs two steps out from the awning and grabs air with his left hand; 2.7–3.5s she reaches the right wall, dips and jumps, left hand catching the lower railing of a black iron fire-escape landing, boots bracing against the brick wall as she pulls upward, right fist still holding the chip. Camera: from the south side, tracking right at her speed in a side medium-wide; dips slightly and rebounds as she vaults the crate; from 2.7s it tilts and rises up-right with her jump and slows, ending on her gripping the landing's lower railing, left arm pulling her up; she keeps left-to-right direction, no axis crossing. Environment: continuous slanting rain, steam, abstract neon signs sliding past in the background, puddles reflecting cyan and magenta, the iron railing lit by neon, amber light leaking between the fingers of her right fist. End: hacker gripping the landing's lower railing with her left hand, boots braced on the wall, body pulling upward, right fist guarding the chip; broker far behind at left. Keep characters, outfit, props and screen direction consistent, no clipping; no subtitles, watermark or readable text.
```

### SHOT-005｜平台收束 + 定格｜2.5s（00:12.5–00:15.0）

- **主体/外观/道具**：`CHAR-001@V1` 女黑客（湿银白短发、左鬓青发夹、黑短款高领机能雨衣、左腕青终端、右胯小黑包）；`CHAR-002@V1` 买家（灰寸头、深灰长风衣，左下背景虚焦）；`OBJ-001` 琥珀金芯片在女黑客右手；`LOC-001` 右侧墙黑铁消防梯平台。
- **景别/角度**：中近景，平视略低机位。
- **运镜/速度**：平台侧面中近景，起幅随她翻上栏杆微微升起；0.6–1.9s 极慢前推，1.9–2.5s 停稳定格；不环绕、不越轴。
- **起始状态**：女黑客正从消防梯平台栏杆外侧翻上，左手撑住黑铁栏杆，右拳把芯片护在胸前，身体正在直起；背景左下虚焦处买家在雨棚下仰望。
- **结束状态**：她站在平台上，右拳握着芯片停在胸前，眼睛看向左下，嘴角带一丝若有若无的笑，雨仍在落。
- **动作节拍**：0–0.6s 左手撑栏、翻上平台站起，雨珠从下颌滴落；0.6–1.0s 垂眼看向左下；1.0–1.6s 右手抬到眼前张开，显示发光芯片；1.6–1.9s 收拢手指握住芯片，左嘴角极轻一挑；1.9–2.5s 保持姿态，镜头停稳定格。
- **光/环境/氛围**：左后青霓虹勾发丝与肩线，右侧品红环境光，琥珀芯片光照亮面部；芯片握拢后暖光从指缝收窄；持续夜雨、棚下品红虚化闪烁；冷静、掌控、余韵。
- **衔接/锁点**：直接承接 `SHOT-004` 左手抓平台下沿栏杆上拉，本镜从左下翻上同一平台栏杆；`OBJ-001` 在右手，背景买家位于左下，机位不越轴；结尾定格留 0.6s 余韵。
- **本镜追加负面词**：芯片在左手或消失，右手空拳，脸上无琥珀光，买家背景消失，大笑，看向右侧，环绕镜头。
- **Additional negative (EN)**: chip in the left hand or missing, empty right fist, no amber light on her face, missing broker in the background, broad laughing smile, looking right, orbiting camera.

**中文提示词**

```text
2.5秒，中近景，平视略低机位，高精度风格化写实3D动画，16:9，24fps，雨夜霓虹巷，右侧墙上的铁消防梯平台，湿面PBR、体积雨雾、电影运动模糊、浅景深。起始：女黑客（湿银白短发、左鬓青色发夹、黑色短款高领机能雨衣、左腕青色发光终端、右胯小黑斜挎包）正从平台栏杆外侧翻上，左手撑住黑铁栏杆，右拳把芯片护在胸前，身体正在直起；背景左下虚焦处，买家站在雨棚下仰头，身影很小。动作：0–0.6秒她左手撑栏、翻上平台站稳，右手仍把芯片护在胸前，雨珠从下颌滴落；0.6–1.0秒她垂眼看向左下方；1.0–1.6秒右手抬到眼前，拇指和食指张开，琥珀金透明芯片在指间亮起细密电路，暖金光照亮她半边脸、湿发和雨衣高领；1.6–1.9秒她收拢手指把芯片握进右拳，左嘴角极轻地一挑，眼神仍冷；1.9–2.5秒她保持俯视左下的姿态，右拳停在胸前，背景雨棚的品红霓虹虚化闪烁。镜头：平台侧面中近景，平视略低，起幅随她翻上栏杆微微升起；0.6–1.9秒极慢前推，1.9–2.5秒停稳定格，不环绕、不越轴。光线：左后方青色霓虹勾发丝和肩线轮廓，右侧品红霓虹作环境光，琥珀金芯片光照亮面部；芯片握拢后暖光从指缝收窄。结束：女黑客站在平台上，右拳握着芯片停在胸前，眼睛看向左下，嘴角带一丝若有若无的笑，雨持续下落。保持人物外观、服装、芯片在右手一致，无字幕、无水印、无可读文字。
```

**English prompt**

```text
2.5-second medium close-up at eye level, slightly low, high-end stylized photoreal 3D animation, 16:9, 24fps, rainy neon alley on the black iron fire-escape landing high on the right wall, wet PBR surfaces, volumetric rain and steam, cinematic motion blur, shallow depth of field. Start: the female hacker (wet short silver-white hair, cyan hair clip at her left temple, black cropped high-collar techwear rain jacket, glowing cyan terminal on her left wrist, small black crossbody bag at her right hip) is climbing up over the outside of the landing railing, left hand braced on the black iron rail, right fist guarding the chip at her chest, body straightening; in the soft-focus lower-left background, the broker stands tiny under the awning looking up. Action: 0–0.6s she pushes on the rail, steps onto the landing and straightens, right hand still guarding the chip at her chest, rain dripping from her jaw; 0.6–1.0s she looks down-left; 1.0–1.6s she raises her right hand to eye level and parts her thumb and index finger, revealing the thumb-sized translucent amber-gold chip with fine glowing circuitry, warm light washing half her face, wet hair and high collar; 1.6–1.9s she closes her fingers around the chip, the left corner of her mouth lifting in a barely-there half-smile while her eyes stay cold; 1.9–2.5s she holds the downward gaze, right fist at chest height, magenta neon from the awning below flickering out of focus. Camera: side medium close-up, eye level slightly low, rising slightly as she climbs over the railing; a very slow push-in from 0.6–1.9s, then holding still for 1.9–2.5s; no orbit, no axis crossing. Lighting: cyan neon from behind-left rims her hair and shoulders, magenta fills from the right, the amber chip lights her face, its warm glow narrowing between her fingers as she closes her fist. End: she stands on the landing, right fist holding the chip at her chest, eyes down-left, a faint half-smile, rain still falling. Keep her appearance, outfit and the chip in her right hand consistent; no subtitles, watermark or readable text.
```

## 4. 15 秒整段总提示词（仅当工具支持整段/多镜头生成）

> 若工具只支持逐镜生成，直接用第 3 节；整段版不替代逐镜版。是否支持 15s 整段、多镜头输入与首尾帧，需按工具当前文档核对。

**中文整段提示词**

```text
15秒，16:9，24fps，高精度风格化写实3D动画，雨夜霓虹巷，湿面PBR、体积雨雾、电影运动模糊、浅景深。固定锚点：女黑客（湿银白短发、左鬓青色发夹、黑色短款高领机能雨衣、左腕青色发光终端、右胯小黑斜挎包）；买家（灰寸头、深灰长风衣、黑手套）；拇指大琥珀金透明芯片（细电路发光、无文字）装在掌心大拉丝银翻盖盒内（黑内衬、无标识）；巷道为左侧高楼屋顶檐口、右侧湿雨棚、更右黑铁消防梯平台，左侧青霓虹作轮廓光，右侧品红作环境光，琥珀芯片是唯一暖色主光。机位始终在巷子南侧，女黑客始终由左→右，不越轴。0.0–3.0秒：高机位从女黑客蹲伏的左上檐口下降并向右前轻推，露出右下棚下买家打开银盒，芯片发光，她手指收紧、重心前移；3.0–6.0秒：她蹬檐向右下跃出，腾空收腿转髋，雨衣、湿发、包带滞后，前脚掌落到右侧雨棚深屈膝缓冲，水花炸开，单膝低蹲看向右下；6.0–9.0秒：买家正托着打开的银盒，她从左上棚沿翻落，下落中右手钳走芯片，买家合盖夹空，她落地左掌缓冲、右拳把芯片按在胸前，买家向左扑空，她蹬地向右出画；9.0–12.5秒：她右拳护着芯片向右冲刺，左掌撑矮塑料箱侧身翻越，落地继续前冲，买家在左后追出两步抓空，她冲到右墙下跃起，左手抓住黑铁消防梯平台下沿栏杆，双脚蹬墙，身体上拉，右拳仍护住芯片；12.5–15.0秒：她左手撑住同一平台栏杆，从外侧翻上铁梯平台站稳，垂眼看左下，右手抬到眼前张开，琥珀芯片照亮脸，随后握拳，左嘴角极轻一挑，镜头极慢前推后定格。全程持续夜雨、蒸汽、积水反射，人物服装湿透、外观不变，芯片在6.0秒后始终在女黑客右手，银盒始终在买家手中；无对白、无字幕、无水印、无可读文字，不换脸换装，不穿模不滑步。
```

**English sequence prompt**

```text
15-second high-end stylized photoreal 3D animation, 16:9, 24fps, rainy neon alley at night, wet PBR surfaces, volumetric rain and steam, cinematic motion blur, shallow depth of field. Fixed anchors: female hacker (wet short silver-white hair, cyan hair clip at her left temple, black cropped high-collar techwear rain jacket, glowing cyan terminal on her left wrist, small black crossbody bag at her right hip); broker (heavy-set, grey buzz cut, dark grey trench coat, black gloves); a thumb-sized translucent amber-gold chip with fine glowing circuitry and no markings, carried inside a palm-sized brushed-silver hinged case with black foam and no logo; the alley has a high rooftop ledge on the left, a wet awning on the right, and a black iron fire-escape landing farther right, with cyan neon rimming from the left, magenta ambient light from the right, and the amber chip as the only warm light. Camera stays on the south side; the hacker always moves left to right, no axis crossing. 0.0–3.0s: from high above the rooftop, the camera descends past the hacker crouched on the upper-left ledge and pushes forward-right, revealing the broker lower-right under the awning opening the silver case, the chip glowing, her fingers tightening and weight shifting forward; 3.0–6.0s: she drives off the ledge and leaps right and down, tucking and rotating her hips, jacket hem, wet hair and bag strap lagging, lands on the balls of her feet on the right-side awning in a deep knee bend as water bursts outward, holding a low one-knee crouch looking down-right; 6.0–9.0s: as the broker holds the open case, she drops in from the awning edge at upper-left and pinches the chip out with her right thumb and index finger, his gloved hands clap shut on empty air, she lands with her left palm bracing and right fist pressing the chip to her chest, the broker lunges left and grabs nothing, and she pushes off out frame right; 9.0–12.5s: she sprints right with the chip in her right fist, plants her left palm on a low plastic crate and vaults sideways, lands and keeps running, the broker takes two chasing steps behind at left and grabs air, then at the right wall she jumps, catches the lower railing of the black iron fire-escape landing with her left hand, braces her boots on the wall, right fist still guarding the chip as she pulls up; 12.5–15.0s: left hand on the same landing railing, she climbs up over the outside of the railing onto the fire-escape landing, straightens, looks down-left, raises her right hand to eye level and parts her fingers to show the glowing amber chip, closes her fist with a faint lift at the left corner of her mouth, and the camera eases into a very slow push-in and holds. Continuous night rain, steam, puddle reflections; costumes stay soaked; keep faces, outfits and props consistent, the chip in her right hand after 6.0s and the silver case with the broker throughout; no dialogue, subtitles, watermark or readable text; no clipping, sliding or floating.
```

## 5. 工具适配与核对槽位

- **逐镜优先**：若目标工具单次只稳定输出 2–5s 镜头，按第 3 节逐镜生成。支持“上一镜尾帧作为下一镜首帧/参考”时，用 `SHOT-001` 尾帧接 `SHOT-002` 首帧，以此类推；不支持时直接复制每镜提示词的“起始状态”段。
- **整段备用**：只有确认工具支持 15s 整段或多镜头输入时，才使用第 4 节整段提示词。
- **超短片段拆分**：若工具单条时长不足 3.5s，`SHOT-004` 可在 1.9s 落地处拆成 2.0s（冲刺+翻箱落地）+ 1.5s（继续跑+抓平台栏杆），合计仍为 3.5s；其余镜头按 2.5–3.0s 逐镜生成。
- **待核对的工具槽位**（未指定工具，不写伪参数）：单次时长档位 / 15s 整段与多镜头支持 / 画幅 / 帧率 / 参考图与首尾帧 / 角色一致性功能 / 负向词独立字段 / 运镜或运动强度面板。
- **负向词字段**：若工具没有独立负向词栏，将第 1 节通用负面词压缩成「避免：换脸换装、多余手指、芯片换手或消失、穿模滑步、可读文字、字幕水印、风格漂移」追加在提示词末尾；若超长，优先保留人物一致性与道具连续性。
- **画幅变更**：本分镜按 16:9 构图。改 9:16 时需重排 `SHOT-001/004` 的横向关系，并让 `SHOT-002/003/005` 保持人物居中纵向构图，不要直接裁切掉买家或芯片。
