# 《雾港钟声》制作方案 V1

> 20 秒开场落地样段 × 12 章视觉/声音总纲｜项目 slug：`mist-harbor`｜日期：2026-12-26

## 0. 方案头与交付清单

| 项目 | 内容 |
|---|---|
| 故事依据 | 民国悬疑《雾港钟声》｜12 章｜女主沈雾是修钟匠｜核心场景：雾港码头、钟楼｜关键道具：停在 3:17 的怀表｜结局：沈雾在钟楼设局揭穿养父【均为已确认】 |
| 本次交付（仅五项） | ① 分镜：SC-001 开场，SHOT-001–004，共 20.0s；② 图片提示词：IMG-001–006（人物、场景、关键道具）；③ 2D 动画提示词：ANIM-001–004；④ 配音与音效设计：声线、旁白、环境声、音效、音乐 brief、同步表；⑤ 剪辑与调色方案：EDL、转场、12 章色彩弧线、字幕与导出 |
| 范围外（不生成） | 小说/剧本正文、3D 动画、封面与发布文案、衍生周边 |
| 规格默认 | 16:9｜1920×1080｜24fps｜20.0s 开场样段｜2D 手绘赛璐璐 + 厚涂背景｜中文旁白与字幕｜中英提示词｜工具中立 |
| 交付模式 / 深度 / 语言 | 一次整合交付 / 专业版 / 中文说明，图片与 2D 动画提示词中英双语【AI 代定】 |
| 方案状态 | V1 待验收；开工前先核对第 1.2 节“待定 / 待核对”项 |
| 状态说明 | `已确认`＝定稿信息，直接采用；`AI 代定`＝为制作先定、可改；`待定 / 待核对`＝定稿或工具未提供，下游已做可逆处理 |

**交付物清单**

1. **分镜**：4 个镜头，时长合计 `5.0 + 4.0 + 5.0 + 6.0 = 20.0s`。
2. **图片提示词**：6 张卡——沈雾标准形象、养父标准形象、雾港码头、钟楼外景、钟楼钟室、3:17 怀表。
3. **2D 动画提示词**：4 张卡，与 4 个镜头一一对应，含关键帧、中间帧、图层、运镜与中英提示词。
4. **配音与音效**：2 份声线档案、1 条开场旁白、1 条环境声床、6 个音效点、1 条 20 秒音乐 brief、1 张同步表。
5. **剪辑与调色**：20.0 秒 EDL、转场动机、调色 brief、12 章色彩/声音/剪辑弧线、字幕与导出规范。

---

## 1. 定稿依据与制作边界

### 1.1 已确认事实（直接采用）

- 类型与篇幅：民国悬疑，12 章。
- 主角：沈雾，职业是修钟匠。
- 核心场景：雾港码头、钟楼。
- 关键道具：停在 3:17 的怀表。
- 结局：沈雾在钟楼设局，揭穿养父。

### 1.2 为制作先定的默认与待核对项

| 项目 | 本方案采用 | 状态 | 若与定稿不同 |
|---|---|---|---|
| 开场样段 | 取 CH-001 开头：雾港夜归 → 码头看表 → 仰望钟楼，做 20.0s 无画内对白开场（仅一句画外旁白） | AI 代定 | 只平移/替换对应镜头，不动其余模块 |
| 沈雾 | 26 岁；视觉锚点见第 2 节 | AI 代定 | 改名/年龄只替换对应锚点文字 |
| 养父 | 本方案暂名“沈伯年”，约 55 岁、左撇子、钟楼守钟人 | AI 代定 | 姓名须以定稿为准；其余外观锚点可保留或替换 |
| 钟楼钟面 | 开场被雾遮挡，不交代读数，也不写死钟楼是否停摆 | 待定 | 若定稿明确钟面状态，可在 SHOT-004 补一个不抢戏的细节，但不要与怀表 3:17 混淆 |
| 怀表内侧 | 本段只看到打开的 3:17 表盘，不展示内盖刻字 | 待定 | 若定稿有刻字，只扩展 IMG-006 与 ANIM-003 的左侧表盖区域 |
| 开场旁白 | 一句沈雾画外回望式旁白，可删而不破画面 | AI 代定 | 可整句删除，时长改由环境声与钟声填满 |
| 规格与工具 | 16:9、1920×1080、24fps、2D 手绘赛璐璐 + 厚涂；工具未指定 | AI 代定 / 待核对 | 画幅、帧率、工具参数按最终平台与工具文档调整 |

---

## 2. 资产锚点总表（唯一事实源）

### 2.1 角色、场景、道具

| 类型 | ID | 名称 / 版本 | 固定锚点（跨模块复制使用） | 状态 |
|---|---|---|---|---|
| 角色 | `CHAR-001` | 沈雾@V1 | 26 岁修钟匠，清瘦；**右眼尾下方一颗小痣**；**乌黑及肩直发束成低马尾，黄铜小齿轮发簪固定**，额前几缕碎发微湿；**墨青色立领斜襟短袄**（黄铜小圆扣，袖口卷至小臂露灰布衬里）+ 炭黑直筒长裤 + 黑色系带短靴；**深褐皮革工具腰包**（小号黄铜放大镜、细镊子）；**左胸斜襟扣间垂一段黄铜怀表链**；神情克制警觉 | 身份、姓名已确认；年龄与视觉细节 AI 代定 |
| 角色 | `CHAR-002` | 养父（暂名沈伯年）@V1 | 约 55 岁，清瘦挺拔；**灰白短发向后梳**；瘦长脸、高眉骨、眼角与法令纹深；**深褐色立领长衫 + 炭黑对襟马甲**、旧布鞋；**左腰挂一串旧黄铜钟楼钥匙**；**左撇子**（左手持物、左手施力）；神情温和克制、看不出情绪 | 养父身份、终局被揭穿已确认；姓名、年龄、外观、左撇子 AI 代定 |
| 场景 | `LOC-001` | 雾港码头@V1 | 民国海港，夜，浓雾夹细雨；湿石板岸面 + 木栈桥自画面左下伸向右中；**左侧熄灯蒸汽货轮剪影、右侧铁缆桩/粗麻缆绳/旧煤油风灯、右后高坡钟楼**；冷青灰 + 雾白 + 煤油暖黄；水面与湿地有拉长倒影 | 核心场景已确认；布局与光色 AI 代定 |
| 场景 | `LOC-002` | 雾港钟楼·外景@V1 | 右三分线高塔；青灰条石与灰褐旧砖混砌；尖坡钟顶；**雾中不可读的深色钟面**；**钟室破损木百叶窗**（仅 `SHOT-004` 的 17.4–18.4s 透出一线煤油暖光，其余全暗）；塔基没入浓雾；冷青灰主调 | 核心场景已确认；视觉细节 AI 代定；塔钟是否停摆待定 |
| 场景 | `LOC-003` | 钟楼·钟室@V1 | 顶层圆形砖木钟室；**左铁梯、中央巨型青铜钟、右后裸露齿轮机芯、后方（北侧）破损木百叶窗**；机芯旁矮台上一盏煤油提灯，暖光只照铜钟下缘与齿轮；地面旧木板积尘返潮 | 终局场景已确认；空间布局 AI 代定；设局机关按定稿待核对 |
| 道具 | `OBJ-001` | 停在 3:17 的怀表@V1 | 黄铜猎表式怀表，直径约 5 cm；圆形表盖满刻细密云纹，表壳右下缘一道旧磕痕；表盖在 9 点位置铰接、打开后翻向表盘左侧；象牙白表盘、黑色罗马数字、蓝钢指针；**时针刚过 III、分针准确指在 17 分、秒针静止在 12，清晰停在 3:17**；细黄铜链；无品牌、无多余文字 | 3:17 与关键道具已确认；造型 AI 代定；**表盘读数须用矢量/贴图层校正，不能只靠生成** |
| 风格 | `STYLE-001` | 2D 民国海港悬疑@V1 | 手绘赛璐璐角色 + 厚涂背景；深褐墨线勾边，人物 2–3 层阴影；低饱和冷青灰为底，煤油暖黄与黄铜金为暖点；中高对比、暗部保留层次；灯与黄铜带柔和高光光晕（halation），轻胶片颗粒、轻微暗角 | AI 代定 |

### 2.2 全局色板与不可变锁点

- **主色**：深墨青 `#12282D`、冷青灰 `#2E4A4F`
- **辅色**：雾灰白 `#C9D2CE`、煤油暖黄 `#E0A458`
- **点缀**：黄铜金 `#B98A3E`、象牙白表盘 `#E8E0CC`；暗朱红 `#7C2F2A` **仅留给终局高潮，开场 20 秒不使用**
- **肤色**：自然暖象牙 `#D8B8A0`，冷光下仍保留暖度，不灰绿
- **六条全片锁点**：
  1. 怀表读数永远 3:17，秒针不走；表盘由独立矢量层承载。
  2. 沈雾四个不可变锚点：右眼尾小痣、低马尾 + 黄铜齿轮发簪、墨青立领短袄 + 左胸表链、深褐工具腰包。
  3. 养父不可变锚点：灰白后梳发、深褐长衫 + 炭黑马甲、左腰黄铜钥匙串、左撇子习惯。
  4. 码头空间：左船、右灯、栈桥左下→右中、钟楼远右高坡；人物运动左→右。
  5. 风与雨：风从海面左侧来，雨丝自左上斜向右下；伞面向左上微倾，衣摆/马尾向右滞后。
  6. 开场只出现一次钟声，只一下；12.6 秒后绝不出现怀表滴答声。

---

## 3. 统一编号贯穿表

| 镜头 / 时段 | 时长 | 功能 | 图片锚点 | 2D 动画 | 声音 | 剪辑 / 调色 |
|---|---|---|---|---|---|---|
| `SHOT-001` 00:00.0–00:05.0 | 5.0s | 建立雾港 + 钟楼入画 | `IMG-003`（码头基准）；远景塔身参照 `IMG-004` | `ANIM-001` | `AMB-001`、`SFX-001`、`BGM-001` | EDL #1｜冷青建立，暖点极小 |
| `SHOT-002` 00:05.0–00:09.0 | 4.0s | 沈雾出场，左→右过码头 | `IMG-001`（沈雾@V1） | `ANIM-002` | `AMB-001`、`SFX-002`、`BGM-001` | EDL #2｜暖灯扫过人物 |
| `SHOT-003` 00:09.0–00:14.0 | 5.0s | 取表、开盖、定格 3:17 | `IMG-006`（怀表特写基准）；`IMG-001` | `ANIM-003` | `SFX-003`、`SFX-004`、`FS-001`、`BGM-001` | EDL #3｜暖光集中，12.6s 抽空 |
| `SHOT-004` 00:14.0–00:20.0 | 6.0s | 雾中钟楼，一声钟，悬念钩子 | `IMG-004`（钟楼外景；亮窗态） | `ANIM-004` | `SFX-005`、`SFX-006`、`AUD-001`、`BGM-001` | EDL #4｜冷调回压，18.2s 叠片名 |
| **合计** | **20.0s** | — | — | — | — | **通过** |

> 备用资产：`IMG-002` 养父与 `IMG-005` 钟室为后续章节及终局准备；不进入本 20 秒开场分镜，但使用同一套锚点与色板。全片文件命名：`mist-harbor_<模块>_<ID>_v1.<ext>`。

---

## 4. ① 分镜｜SC-001 开场｜20.0s

**场景**：`SC-001`｜外景｜雾港码头｜夜（浓雾、细雨）  
**人物**：沈雾（CHAR-001@V1）  
**目标总时长**：20.0s｜**镜头数**：4｜**画幅/帧率**：16:9、24fps【AI 代定】  
**视觉风格**：2D 手绘赛璐璐 + 厚涂背景（STYLE-001）

### 4.1 镜头表

| 镜号 | 场次 | 时长 | 景别 / 角度 | 画面与动作（起→过→止） | 运镜 | 光线 / 色彩 | 声音 | 衔接下一镜 |
|---|---|---|---|---|---|---|---|---|
| `SHOT-001` | SC-001 | 5.0s | 大远景，低机位略仰 | 起：贴水面与湿石倒影；过：上摇经过栈桥、铁缆桩、左侧货轮、右侧风灯，2.6s 雾退开，右后高坡钟楼入画；止：钟楼在右上三分线，风灯在右中景，画面停稳 | 低机位缓慢上摇（0–3.4s，缓起—匀—缓停），3.4–5.0s 固定 | 冷青灰月光/雾散光；右侧风灯与左侧舷灯为暖黄点光；水面拉长倒影 | `AMB-001` 水/风/雨底噪；`SFX-001` 船笛 1.0–3.8s；`BGM-001` 低频渐入；4.7s 伞雨/脚步前探 | 声音先行 J-cut（伞雨/脚步 4.7s 入）→ 硬切 5.0s |
| `SHOT-002` | SC-001 | 4.0s | 全景，侧面平视 | 起：沈雾从画左入画，左肩微靠黑伞，右手垂在工具腰包旁；过：左→右走 4 步，经过右侧风灯暖光，衣摆/马尾滞后；止：并步停稳，右手横过身前伸向左胸内袋，指尖触袋口，视线下垂 | 侧向跟移，与人物同速向右；3.2–4.0s 随人物减速停稳；机位保持人物右侧（临水侧） | 暖灯自右侧扫过脸与短袄；冷青雾光勾背；湿地反光；墨青短袄不融进背景 | `AMB-001`；`SFX-002` 四次湿石脚步 5.3/6.05/6.8/7.55s、伞雨、08.15s 并步轻擦；无对白 | 动作匹配硬切：右手触袋口 → `SHOT-003` 同姿起 |
| `SHOT-003` | SC-001 | 5.0s | 中近景（3/4 正面，面朝画右）→ 大特写 | 起：右手在左胸袋口；过：探袋→掏出闭合怀表→右拇指拨开表盖→抬至胸前低头看表→镜头推至表盘；止：大特写停在 3:17，雨珠滑过表镜，拇指稳住表缘，秒针不动 | 同一镜头持续推近：0–2.0s 极缓，2.0–3.6s 加速推至表盘，3.6–5.0s 停稳；背景风灯虚化为暖色光斑 | 右侧煤油暖灯为主光，打亮右手、表壳、下半张脸；冷青雾光补左；表盘象牙白保持干净；背景压暗 | `SFX-003` 链碰 10.1s、开盖「咔」10.9s；`BGM-001` 12.6s 掐断；`SFX-004` 齿轮卡住即止；12.6s 后无滴答，只余伞雨；13.9s 钟声前探 | 声音先行 J-cut（钟声 13.9s 前探）+ 硬切 14.0s |
| `SHOT-004` | SC-001 | 6.0s | 大远景，低机位仰拍 | 起：钟楼立于右三分线，塔基没入浓雾；过：镜头缓推，雾层横移；17.2s 百叶轻动，17.4s 钟室透出一线煤油暖光，18.4s 雾团吞没暖光；止：冷青塔影停稳，18.2–19.8s 叠片名《雾港钟声》，末 0.6s 压暗淡出 | 固定低机位缓慢前推（0–5.2s），5.2–6.0s 停稳；不手持、不摇镜 | 冷青月光/雾散光；钟室暖窗为唯一暖点，仅 17.4–18.4s 可见；钟面被雾遮，不交代读数 | `SFX-005` 钟声 13.9s 起音、长尾至约 18.5s；`AUD-001` 15.2–18.9s；`SFX-006` 百叶轻碰 17.2–17.55s；`BGM-001` 让位旁白，19.5s 渐弱 | 后期片名 18.2–19.8s 叠于冷青塔影 + 末 0.6s 压暗淡出；20.0s 切黑 |
| **合计** | — | **20.0 / 20.0s** | — | — | — | — | — | **通过** |

### 4.2 镜头详细卡

#### SHOT-001｜码头雾起·钟楼入画｜5.0s（00:00.0–00:05.0）

- **景别 / 角度 / 运镜**：大远景，低机位略仰；固定机位缓慢上摇 0.0–3.4s，3.4–5.0s 固定；上摇完成“水面倒影 → 栈桥风灯 → 右后钟楼”的信息揭示。
- **画面 / 动作节拍**：0.0s 起幅贴近湿石与积水，倒影占下 1/3；1.6s 摇过木栈桥与铁缆桩，右侧风灯入画；2.6s 雾短暂退开，钟楼剪影进入右上三分线；3.4s 构图停稳；3.8s 风灯再轻闪一次；5.0s 保持一息，等声音先行切出。
- **环境动态**：细雨自左上斜落；远景雾与近景雾分层横移；水面涟漪晃动倒影；缆绳轻摆；货轮烟囱一缕薄烟向右缓飘。无人物。
- **灯光 / 色彩**：冷青灰月光与雾中散射光为环境主光；右侧风灯、左侧舷灯为暖黄点光；黑位保留栈桥与水面层次，不做死黑。
- **声音**：`AMB-001` 0.0s 起；`SFX-001` 船笛 1.0–3.8s；`BGM-001` 0.5s 低频渐入，2.6s 钟楼入画处叠高泛音；4.7s 伞雨/脚步作 J-cut 前探。
- **起始状态**：低机位，水面与湿石倒影在下 1/3，木栈桥从画面上缘切入，钟楼尚未入画。
- **结束状态**：钟楼在右上三分线，塔基入雾、钟面不可读，栈桥风灯在右中景，雾层保持到 5.0s。
- **衔接**：声音先行 J-cut → 5.0s 硬切 `SHOT-002`。
- **连续性锁点**：`LOC-001` + `LOC-002` 远景；左船、右灯、栈桥左下→右中、钟楼远右；风向海面左→右；无文字、无人物、无清晰钟面读数。

#### SHOT-002｜沈雾过码头｜4.0s（00:05.0–00:09.0）

- **景别 / 角度 / 运镜**：全景，侧面平视；侧向跟移，镜头与沈雾同速向右；3.2–4.0s 随她减速并停稳；机位保持在她右侧（临水侧），不越轴。
- **画面 / 动作节拍**：0.0s 左脚前迈，自左三分线入画，侧身朝画右，左手握黑伞伞柄、伞面微向左上倾，右手垂在右侧工具腰包旁；0.30s、1.05s、1.80s、2.55s 四次落脚，步幅稳；2.55–3.17s 减速，右脚落实后左脚并步，3.15s 湿石上轻轻一擦；3.25s 后右手离开工具腰包，横过身前伸向左胸内袋，4.0s 指尖触到袋口；视线始终看向右前方，末段落向自己左胸。
- **表情 / 身体**：平静警觉，下颌微收，双唇闭合；步态重心平稳，停步时肩部先松、右手后起，不做多余小动作。
- **服装 / 头发 / 道具**：墨青短袄下摆、低马尾发丝比身体晚 2 帧摆动，黄铜齿轮发簪固定发间、随头部转动并反光；工具腰包轻摆，黄铜放大镜与镊子轻碰；左胸黄铜表链随停步轻晃后贴回衣面；黑伞全程只在左手，伞沿不遮脸；右手不入镜持物。
- **环境 / 光影**：雨打伞面、湿石反光；右侧风灯进入画面后，暖黄光从右前方扫过她的右脸、短袄肩线与发簪，再退回轮廓光；冷青雾光从背后勾出肩线；背景货轮、雾、栈桥多层视差。
- **声音**：`AMB-001` 持续；`SFX-002` 足迹 5.30/6.05/6.80/7.55s、并步轻擦 8.15s、伞面细雨与衣料/腰包轻响；`BGM-001` 低调脉冲，不逐步踩点；无对白、无口型。
- **起始状态**：她从画左入画，左脚在前，黑伞在左手，右手垂在右侧工具腰包旁，人物位于左三分线，右方留出行走空间。
- **结束状态**：人物停在右侧风灯下，右脚微前、双脚并稳，左手仍持伞，右手指尖搭在左胸内袋口，视线下垂看左胸，为下一镜取表动作蓄势。
- **衔接**：动作匹配硬切 → `SHOT-003` 起幅保持右手在袋口、视线下垂的同一姿态与朝向。
- **连续性锁点**：`CHAR-001@V1`（右眼尾痣 / 低马尾 + 齿轮发簪 / 墨青短袄 + 左胸表链 / 深褐工具腰包）；`OBJ-001` 仍在左胸内袋，仅表链可见；屏幕方向左→右；冷青底 + 右侧暖灯。

#### SHOT-003｜停在 3:17｜5.0s（00:09.0–00:14.0）

- **景别 / 角度 / 运镜**：中近景，3/4 正面、面朝画右、机位略微偏低 → 大特写；**一个连续推近镜头**：0.0–2.0s 极缓轻推，2.0–3.6s 加速推至表盘，3.6–5.0s 停稳；推近过程中背景风灯虚化为大块暖色光斑，伞沿从左上滑出画外。
- **画面 / 动作节拍**：
  - 0.0s：右手指尖搭在左胸内袋口，左肩仍靠黑伞伞柄；视线下垂。
  - 0.0–0.6s：右手指探入袋口，肩微沉，作预备。
  - 0.6–1.4s：右手将闭合的怀表从袋中带出，黄铜链自左胸纽扣间滑出，链碰轻响；左胸表链受力拉直后回落。
  - 1.4–1.9s：右掌托住表身，右拇指在表盖 9 点铰链对侧拨开表盖；1.9s 表盖翻开「咔」一声，盖面翻向画面左上。
  - 1.9–3.6s：右腕抬至胸前，头微低，目光落在表盘；镜头持续推近至表盘占画面中心偏右；左肩与黑伞在左上角只剩虚化边缘。
  - 3.6–5.0s：大特写停在 3:17；右拇指稳住表壳下缘、避开右下缘磕痕后冻结；秒针静止在 12；13.0–13.8s 一滴雨珠落在表镜边缘并缓慢下滑，不遮指针与罗马数字；13.9s 钟声极轻前探。
- **表情**：平静警觉 → 眉心轻收、眼睑微垂、嘴唇抿紧，下颌略绷；不惊恐、不落泪、不开口。
- **声音**：`AMB-001` 在推近后转为伞面细雨近声；`SFX-003` 链碰 10.1s、开盖 10.9s；`BGM-001` 9.0–12.6s 抽薄，12.6s 与 `SFX-004` 同帧掐断；12.6s 后无怀表滴答；`SFX-005` 13.9s 前探 0.1s。
- **起始状态**：中近景，右手在左胸袋口，视线下垂，左手持伞，背景风灯在右后方虚化。
- **结束状态**：大特写，打开的怀表占画面中心偏右，象牙白表盘清晰显示 3:17，右拇指停在表缘，一滴雨珠滑到表镜下缘；伞沿与冷雾退到画外/虚化背景。
- **衔接**：声音先行 J-cut（钟声 13.9s 入）+ 硬切 14.0s → `SHOT-004`。
- **连续性锁点**：`CHAR-001@V1`；`OBJ-001@V1` 在右手，表盖翻向画面左上，3:17 读数不变，秒针不动；左手持伞不换手；无画内对白、双唇闭合、不对口型。

#### SHOT-004｜雾中钟楼·一声钟｜6.0s（00:14.0–00:20.0）

- **景别 / 角度 / 运镜**：大远景，低机位仰拍；固定机位缓慢前推 0.0–5.2s（起幅塔基入雾，落幅塔身占右三分线并略微压近），5.2–6.0s 停稳；不手持、不摇镜。
- **画面 / 动作节拍**：
  - 0.0s：钟楼立于画面右三分线，尖顶入雾，塔基隐没；雨丝斜落，雾层缓慢横移。
  - 3.2–3.4s（17.2–17.4s）：钟室层破损木百叶被风顶开一道缝，轻碰一声。
  - 3.4–4.4s（17.4–18.4s）：百叶缝里透出一线极淡的煤油暖光，轻闪两下，像有人在钟室内提灯。
  - 4.4–6.0s（18.4–20.0s）：一团浓雾横过钟室，暖光被完全吞没；塔身回到冷青剪影；后期片名在 18.2–19.8s 叠于冷青塔影，末 0.6s 画面压暗使片名淡出。
- **环境 / 光影**：无闪电、无人物剪影；钟楼钟面被雾与仰角遮住，不读时；冷青月光/雾散光为主，钟室暖窗是全画面唯一暖点；雨丝、雾团、湿石高光与 `SHOT-001` 保持同一风向与色温。
- **声音**：`SFX-005` 钟声 13.90s 起音（前探 0.1s），单声闷钟，长尾至约 18.5s；`AUD-001` 沈雾画外旁白 15.2–18.9s；`SFX-006` 百叶轻碰 17.20–17.55s；`BGM-001` 15.2s 起让位旁白，18.9s 后轻回，19.5s 渐弱，20.0s 收尾。
- **起始状态**：低机位仰拍，钟楼在右三分线，塔基入雾，钟室窗全暗，只有雨雾与冷青塔影。
- **结束状态**：雾团合拢吞没钟室暖光，塔身冷青停稳，画面末 0.6s 压暗，片名《雾港钟声》在后期叠于画面中下部。
- **衔接**：承接 `SHOT-003` 的表盘定格与钟声前探；20.0s 切黑进入正片/下一段。片名 `TITLE-001` 为后期叠加，不占生成画面与时长。
- **连续性锁点**：`LOC-002@V1`（右三分线 / 塔基入雾 / 钟面不可读 / 钟室暖窗 17.4–18.4s 可见）；风向、雨向同 `SHOT-001`；沈雾本镜画外，无口型。

---

## 5. ② 人物 / 场景图片提示词

### 5.1 批次说明与锚点引用

- **项目 / 批次**：`mist-harbor`｜人物与场景锚点图｜V1｜中英双语（两版各自完整可复制）
- **画幅**：角色标准形象 3:4；场景与怀表特写 16:9
- **风格锚点**：`STYLE-001`——2D 手绘赛璐璐角色 + 厚涂背景；深褐墨线；低饱和冷青灰 + 煤油暖黄 + 黄铜金；中高对比、开放暗部；柔和高光光晕、轻胶片颗粒。
- **目标工具**：未指定 → 工具中立；不写伪参数。有参考图功能时，先出 `IMG-001/002` 作角色基准、`IMG-003/004/005` 作场景基准、`IMG-006` 作怀表基准；后续每次只改一个变量（表情、机位或光），保留锚点。参考图数量、权重、风格强度、负面词字段是否支持，按实际工具文档核对。

| 引用资产 | 中 / 英锚点关键词 |
|---|---|
| `CHAR-001@V1` | 右眼尾小痣 / 低马尾 + 黄铜齿轮发簪 / 墨青立领短袄 + 左胸黄铜表链 / 深褐工具腰包 ｜ mole below outer corner of right eye / low ponytail with brass gear hairpin / ink-teal stand-collar jacket with left-breast brass chain / dark brown leather tool belt |
| `CHAR-002@V1` | 灰白后梳发 / 深褐长衫 + 炭黑马甲 / 左腰黄铜钥匙串 / 左撇子 ｜ slicked-back grey-white hair / dark brown long gown under charcoal vest / brass key ring at left waist / left-handed |
| `LOC-001@V1` | 左货轮、右风灯、栈桥左下→右中、远右钟楼 ｜ freighter left, lantern right, pier lower-left to mid-right, tower far right |
| `LOC-002@V1` | 右三分线高塔、雾中不可读钟面、钟室百叶窗（暖光仅 `SHOT-004` 中段短暂出现）、塔基入雾 ｜ tower on right third, fog-veiled unreadable clock face, belfry louver window with brief warm glow in SHOT-004 only, base lost in mist |
| `LOC-003@V1` | 左铁梯、中央青铜钟、右后裸机芯、后方百叶窗 ｜ ladder left, bronze bell center, exposed gears right-rear, louver windows rear |
| `OBJ-001@V1` | 3:17、云纹表盖、右下旧磕痕、蓝钢指针、细黄铜链 ｜ 3:17, cloud-engraved cover, small dent on lower-right rim, blued-steel hands, thin brass chain |

### 5.2 提示词卡

#### IMG-001｜人物标准形象｜CHAR-001 沈雾@V1｜3:4

- **用途 / 瞬间**：全身正面标准形象，作为沈雾所有镜头、所有 2D 动画卡的角色锚点图。
- **构图 / 光色**：全身居中，头顶与脚下留白，平视，中焦人像镜头感，浅景深；深青灰雾状渐变背景 + 右后方虚化暖灯光斑；右后暖轮廓光、左前冷青柔光。
- **必须保留**：右眼尾下方小痣；低马尾 + 黄铜齿轮发簪；墨青立领短袄 + 左胸黄铜表链；深褐工具腰包。怀表在左胸内袋，本图只露表链，不展示表盘。
- **中文提示词**：

```text
26岁东亚女性修钟匠沈雾，清瘦，冷白肤色，右眼尾下方一颗小痣；乌黑及肩直发束成低马尾，用一支小黄铜齿轮发簪固定，额前几缕碎发微湿；穿墨青色立领斜襟短袄（黄铜小圆扣，袖口卷至小臂露灰布衬里）、炭黑直筒长裤、黑色系带短靴；腰间系深褐皮革工具腰包，内插小号黄铜放大镜与细镊子，左胸斜襟扣间垂一段黄铜怀表链；全身正面站姿，重心落在右脚，双手自然垂放、右手轻搭工具腰包边，神情克制警觉，直视镜头；背景为深青灰雾状渐变与右后方一枚虚化暖色煤油灯光斑，无具体场景；全身完整入画，人物居中，头顶与脚下留白，平视，中焦人像镜头感，浅景深；右后方暖灯勾出肩线与发簪轮廓光，左前方冷青柔光补面；深青灰、雾白为主，黄铜金与墨青短袄为锚点；2D手绘赛璐璐角色设定图，深褐墨线勾边，2–3层阴影，细腻布料与黄铜质感，轻胶片颗粒；高细节、解剖正确、五指清晰、锚点完整；竖版3:4。
```

- **English prompt**：

```text
Shen Wu, a lean 26-year-old East Asian woman watchmaker with cool pale skin and a small mole below the outer corner of her right eye; shoulder-length black hair in a low ponytail held by a small brass gear hairpin, a few slightly damp strands on her forehead; wearing an ink-teal stand-collar cross-buttoned short jacket with small round brass buttons and sleeves rolled to the forearms over grey lining, charcoal straight trousers, black lace-up ankle boots; a dark brown leather tool belt holding a small brass magnifier and slim tweezers, a brass pocket-watch chain looping from her left breast button. Full-body frontal standing pose, weight on her right foot, hands relaxed, right hand lightly resting at the tool belt, restrained alert expression, looking at the camera. Background: abstract deep teal-grey mist gradient with one blurred warm kerosene lamp glow at rear right, no specific location. Full figure centered with headroom and floor space, eye-level, medium portrait-lens feel, shallow depth of field. Warm rim light from rear right traces her shoulders and hairpin, cool teal fill from front left. Deep teal-grey and fog-white palette, brass-gold and ink-teal anchors. 2D hand-drawn cel character reference sheet, dark sepia-ink outlines, two to three shadow tones, detailed fabric and brass, fine film grain. High detail, correct anatomy, clear five-fingered hands, all anchors intact. Vertical 3:4.
```

- **负面（中）**：`多余手指，手部畸形，脸部不对称，右眼尾痣消失或换边，高马尾/披发/发簪消失，短袄变旗袍/洋装/现代外套，墨青变黑或艳蓝，工具腰包消失，左胸黄铜表链消失，露齿笑/甜美表情，少女感，3D塑料质感，写实照片，Q版，文字，水印，LOGO`
- **Negative (EN)**: `extra fingers, deformed hands, asymmetric face, missing or mirrored mole, high ponytail or loose hair, missing hairpin, jacket changed to qipao, Western dress or modern coat, ink-teal changed to black or bright blue, missing tool belt, missing brass chain at left breast, sweet smile, girlish look, plastic 3D render, photorealistic photo, chibi, text, watermark, logo`
- **一致性与参考**：无参考图（本图即角色基准）。后续沈雾图一律引用本图的脸、痣、发簪、短袄、腰包与表链；本图不画打开的怀表，避免与 `IMG-006` 争夺道具锚点。

#### IMG-002｜人物标准形象｜CHAR-002 养父（暂名沈伯年）@V1｜3:4

- **用途 / 瞬间**：全身正面略侧标准形象，作为养父在全片（尤其终局钟室对峙）的角色锚点图。
- **构图 / 光色**：全身居中略偏右，平视，浅景深；背景为深青灰雾状渐变 + 左后方虚化煤油灯光斑；左后暖轮廓光、右前冷青柔光。
- **必须保留**：灰白后梳短发；深褐立领长衫 + 炭黑马甲；左腰旧黄铜钟楼钥匙串；左手持物、右手背在身后（左撇子行为锁点）。
- **中文提示词**：

```text
约55岁东亚男性沈伯年（暂名），沈雾的养父、雾港钟楼守钟人；清瘦挺拔，瘦长脸，高眉骨，眼角与法令纹深，灰白短发向后梳；穿深褐色立领长衫，外罩炭黑对襟马甲，袖口略磨旧，黑色布鞋；左腰挂一串旧黄铜钟楼钥匙；全身正面略侧站姿，重心稳，左手在身前握一把旧黄铜钟钥匙、拇指压住匙柄，右手背在身后，神情温和克制、看不出情绪，目光平静看向镜头；背景为深青灰雾状渐变与左后方一枚虚化煤油灯光斑，无具体场景；全身完整入画，人物居中略偏右，头顶与脚下留白，平视，中焦人像镜头感，浅景深；左后方暖灯勾出灰发与左肩轮廓光，右前方冷青柔光补面；深褐、炭黑与冷青灰为主，黄铜钥匙为唯一点缀；2D手绘赛璐璐角色设定图，深褐墨线勾边，2–3层阴影，旧布与黄铜质感，轻胶片颗粒；高细节、解剖正确、五指清晰；竖版3:4。
```

- **English prompt**：

```text
Shen Bornian (placeholder name), about 55, the adoptive father of Shen Wu and bell-keeper of the Mist Harbor clock tower; a lean, upright East Asian man with a gaunt face, high brow, deep crow's feet and nasolabial folds, grey-white short hair combed back; wearing a dark brown stand-collar long gown under a charcoal front-buttoned vest with slightly worn cuffs, black cloth shoes; an old ring of brass clock-tower keys hanging at his left waist. Full-body frontal three-quarter standing pose, steady weight, left hand holding an old brass clock key in front of him with his thumb pressing the bow, right hand clasped behind his back, gentle composed unreadable expression, calm gaze toward camera. Background: abstract deep teal-grey mist gradient with one blurred kerosene lamp glow at rear left, no specific location. Full figure centered slightly right with headroom and floor space, eye-level, medium portrait-lens feel, shallow depth of field. Warm rim light from rear left traces his grey hair and left shoulder, cool teal fill from front right. Dark brown, charcoal and cool teal-grey palette with brass keys as the only accent. 2D hand-drawn cel character reference sheet, dark sepia-ink outlines, two to three shadow tones, worn cloth and aged brass, fine film grain. High detail, correct anatomy, clear five-fingered hands. Vertical 3:4.
```

- **负面（中）**：`年轻化，脸过于凶狠/漫画式反派，灰发变黑，长衫变西装/现代制服，马甲消失，钥匙串消失或移到右腰，右手持钥匙（应为左手），多余手指，手部畸形，钥匙变现代金属钥匙，3D塑料质感，写实照片，文字，水印`
- **Negative (EN)**: `made younger, cartoon villain sneer, black hair instead of grey-white, long gown changed to suit or modern uniform, missing vest, missing key ring or keys moved to right waist, key held in right hand instead of left, extra fingers, deformed hands, modern keys, plastic 3D render, photorealistic photo, text, watermark`
- **一致性与参考**：无参考图（本图即养父基准）。全片保持左手持物/左手施力；终局即使衣服被雨打湿，也不换装、不换发型；如与定稿姓名不同，只替换提示词首句姓名，不改锚点。

#### IMG-003｜场景基准｜LOC-001 雾港码头@V1｜16:9

- **用途 / 瞬间**：无人空镜基准图，锁定 `LOC-001` 的空间布局与光色，供 `SHOT-001` 背景、`SHOT-002` 调度参考。
- **构图 / 光色**：低机位广角建立镜头，深景深；栈桥从左下引导到右上钟楼；钟楼位于右上三分线；冷青月光/雾散光 + 右侧风灯与左侧舷灯暖点；厚涂背景，柔和高光光晕、轻颗粒。
- **必须保留**：左货轮、右风灯与铁缆桩、栈桥左下→右中、右后高坡钟楼、浓雾吞没塔基、钟面不可读、无人物、无文字。
- **中文提示词**：

```text
民国海港码头，夜，浓雾夹细雨，无人物。低机位贴近湿石板与积水，画面下方是水面倒影；木栈桥自画面左下斜向中景右侧延伸，右侧立着铁缆桩与粗麻缆绳，一盏旧煤油风灯在细雨中微微发光；左侧停泊一艘熄灯的蒸汽货轮剪影，船身几点暗暖舷灯；右后方高坡上，一座青灰条石与灰褐旧砖砌成的钟楼立于雾中，塔基被浓雾吞没，钟面被雾遮住不可读；雨丝自左上斜向右下，雾层缓慢横移，水面涟漪轻晃；低机位略仰，广角建立镜头感，深景深，栈桥、货轮、风灯、钟楼形成左下到右上的引导线，钟楼位于右上三分线；环境主光为冷青月光与雾中散射光，右侧风灯与左侧舷灯为暖黄点光，湿地有拉长倒影；深青灰、雾白为主，煤油暖黄与少量黄铜色点缀；2D手绘厚涂背景，民国海港悬疑氛围，深褐墨线勾勒结构，雾面笔触与轻胶片颗粒，灯与舷灯带柔和高光光晕；高细节、层次清晰、暗部不死黑；横版16:9。
```

- **English prompt**：

```text
A Republic-era harbor quay at night in dense fog and fine drizzle, no people. Low camera close to wet stone paving and shallow puddles, water reflections across the lower frame; a wooden pier runs diagonally from lower left toward mid-right, iron bollards and thick hemp mooring ropes on the right, an old kerosene storm lantern glowing faintly through the drizzle; a dark moored steam freighter with a few dim warm portholes on the left; far back right on high ground, a bell tower of grey-blue stone and weathered grey-brown brick rises into the fog, its base swallowed by mist, its clock face veiled and unreadable. Rain slants from upper left to lower right, fog drifts slowly, water ripples. Low-angle wide establishing shot, deep focus, leading lines from the lower-left pier to the upper-right tower, tower on the upper-right third. Cool teal moonlight and fog scatter as ambient light, the right-side lantern and left ship portholes as small warm amber points, long wet reflections. Deep teal-grey and fog-white palette with kerosene amber and a touch of brass. 2D hand-painted gouache background, Republic-era harbor mystery mood, dark sepia-ink structural lines, visible brushwork, fine film grain, soft halation on lamps. High detail, clear depth layers, open shadows. Horizontal 16:9.
```

- **负面（中）**：`现代货轮/集装箱/霓虹灯/摩天楼/汽车，白天或晴天，人物，钟楼在左侧，风灯过曝成一团白光，钟面出现清晰读数，浓雾完全遮住栈桥，水面无雨无涟漪，3D渲染，照片，文字，水印，广告招牌`
- **Negative (EN)**: `modern cargo ship, shipping containers, neon signs, skyscrapers, cars, daytime or clear weather, people, tower on the left, blown-out lantern, readable clock hands, fog hiding the entire pier, still water without rain or ripples, 3D render, photo, text, watermark, signage`
- **一致性与参考**：无参考图（本图即 `LOC-001` 基准）。`SHOT-001` 的起幅只取本图下半部水面/栈桥，上摇后落在本图构图；`SHOT-002` 沿栈桥左→右调度，风灯始终在人物右侧。

#### IMG-004｜场景基准｜LOC-002 雾港钟楼·外景@V1｜16:9

- **用途 / 瞬间**：钟楼外景基准图，供 `SHOT-004` 低机位仰拍与终局前后“仰望钟楼”的镜头复用。
- **构图 / 光色**：低机位仰拍，钟楼占右三分线；冷青月光/雾散光；钟室百叶窗一线极淡暖黄（亮灯态）为唯一暖点；钟面不可读；厚涂石墙与雾，轻颗粒，暖窗柔和高光光晕。
- **必须保留**：右三分线高塔、塔基入雾、雾中不可读钟面、钟室百叶窗（本图为亮灯态，暖光极淡）、冷青灰石墙。钟面**不显示 3:17**。
- **中文提示词**：

```text
雾港钟楼外景，夜，浓雾细雨，无人物。低机位仰拍，青灰条石与灰褐旧砖砌成的高耸钟楼占据画面右三分线，尖坡钟顶伸入湿雾；塔身被雨雾包裹，沉重石墙有潮湿水痕与深色苔痕；高处深色钟面被雾半遮，指针不可辨认；钟室层破损的木百叶窗后透出一线极淡的煤油暖光；塔基完全隐没在浓雾中，画面左下角只露模糊的栈桥风灯暖点与缆绳剪影；雨丝斜落，雾层缓慢横移；冷青灰月光与雾中散射光为主光，钟室窗的微小暖黄光为唯一暖点，石墙受光面有湿冷高光；深青灰、雾白、炭黑为主，少量煤油暖黄；2D手绘厚涂背景，民国悬疑，深褐墨线，厚涂石墙与雾面笔触，轻胶片颗粒，暖窗带柔和高光光晕；高细节、暗部有层次、钟面不出现可读时间；横版16:9。
```

- **English prompt**：

```text
Exterior of the Mist Harbor bell tower at night in dense fog and fine rain, no people. Low-angle upward view; a tall bell tower of grey-blue stone and weathered grey-brown brick dominates the right third, its pointed roof reaching into wet mist; the tower wrapped in rain and fog, heavy stone walls streaked with damp and dark moss; high on the tower a dark clock face is half-veiled by fog, its hands unreadable; a very faint thread of warm kerosene light leaks through broken wooden louver slats at the belfry level; the tower base disappears into thick mist; only a blurred warm pier-lantern dot and rope silhouettes remain at the lower-left corner. Slanting rain, slowly drifting fog banks. Cool teal moonlight and fog scatter as key light, the tiny warm amber belfry window as the only warm point, wet cold highlights on stone. Deep teal-grey, fog-white and charcoal palette with a touch of kerosene amber. 2D hand-painted gouache background, Republic-era mystery, dark sepia-ink lines, thick painterly stone and mist, fine film grain, soft halation around the warm window. High detail, open shadows, no readable time on the clock face. Horizontal 16:9.
```

- **负面（中）**：`钟面指针清晰，钟面显示3:17或任何具体时间，现代钟楼/玻璃幕墙/电子钟，塔在左侧，钟室灯过亮像探照灯，人物剪影，飞鸟抢镜，闪电，照片，3D渲染，文字，水印，霓虹灯`
- **Negative (EN)**: `readable clock hands, clock face showing 3:17 or any specific time, modern tower, glass curtain wall, digital clock, tower on the left, belfry light blazing like a searchlight, human silhouette, distracting birds, lightning, photo, 3D render, text, watermark, neon lights`
- **一致性与参考**：无参考图（本图即 `LOC-002` 基准）。`SHOT-004` 在本图基础上单独加“暖窗亮起 → 被雾吞没”的动画层；本图只保留极淡暖光作为锚点，不画亮灯峰值。

#### IMG-005｜场景基准｜LOC-003 钟楼·钟室@V1｜16:9

- **用途 / 瞬间**：无人空镜基准图，为终局“钟楼设局、揭穿养父”锁定钟室空间、光源与调度区域；本 20 秒开场不出镜。
- **构图 / 光色**：平视略仰，广角室内全景，深景深；左梯、中钟、右后机芯、后方百叶窗形成清晰表演区；冷青窗光为主，煤油提灯暖黄局部点缀；厚涂砖石/铜锈、薄雾尘、轻颗粒、柔和高光。
- **必须保留**：左铁梯、中央青铜大钟、右后裸露机芯、后方破损百叶窗、煤油提灯只照局部；无人物、无现代设备、无可读文字；**不把具体设局机关画死**，为定稿留调度空间。
- **中文提示词**：

```text
雾港钟楼顶层钟室，夜，无人物。圆形青灰砖石空间，深色木梁横跨顶部；画面中央悬一口巨大的青铜钟，钟锤静止，铜面有旧绿锈与潮湿反光；右侧与右后方是裸露的铸铁与黄铜齿轮机芯、传动轴与配重铁块；左侧墙边一架窄铁梯通向暗处；后方（北侧）破损木百叶窗，雾港码头零星冷青灯火与远处一点暖灯从窗缝切入，在地面投下斜长光条；脚下旧木板积尘返潮，局部水面反光；机芯旁矮台上放一盏玻璃罩煤油提灯，暖黄光只照亮铜钟下缘、齿轮与一角砖墙，其余沉在冷青暗部；平视略仰，广角室内全景，深景深，左侧铁梯、中央铜钟、右侧机芯、后方百叶窗构成清晰表演空间；冷青窗光为主，煤油暖黄为局部点缀，黄铜齿轮有湿润高光；深青灰、炭黑为主，煤油暖黄与旧黄铜色点缀；2D手绘厚涂背景，民国悬疑，深褐墨线勾结构，厚涂砖石、铜锈与雾尘，空气中有细尘与薄雾，轻胶片颗粒，灯光带柔和高光光晕；高细节、暗部有细节、无现代设备与可读文字；横版16:9。
```

- **English prompt**：

```text
Bell chamber at the top of the Mist Harbor clock tower at night, no people. A circular grey-blue brick chamber under dark timber beams; a huge bronze bell hangs at center with its clapper still, its surface mottled with old verdigris and damp reflections; exposed cast-iron and brass gears, drive shafts and counterweights on the right and right-rear; a narrow iron ladder along the left wall rising into shadow; broken wooden louver windows at the rear admit slivers of cold teal harbor light and one distant warm lamp, throwing long angled bars across the floor; dusty, damp old floorboards with patches of reflection; a glass-chimney kerosene hand lantern on a low stand beside the mechanism, its warm light reaching only the lower rim of the bell, the gears and a corner of brick wall, the rest sinking into cool teal shadow. Eye-level to slightly low wide interior shot, deep focus, clear staging space: ladder left, bronze bell center, gears right, louver windows rear. Cool teal window light as key, kerosene amber as local accent, wet highlights on brass gears. Deep teal-grey and charcoal palette with kerosene amber and aged brass. 2D hand-painted gouache background, Republic-era mystery, dark sepia-ink structural lines, thick painterly brick, verdigris, dust and thin haze, fine film grain, soft halation on the lantern. High detail, open shadows, no modern equipment, no readable text. Horizontal 16:9.
```

- **负面（中）**：`人物，现代机械/电灯/科幻管道，钟室变成教堂大殿，铜钟过小或缺钟锤，铁梯在右侧，齿轮干净如新，暖光铺满全屋，火焰过曝，照片，3D渲染，铭牌文字，水印`
- **Negative (EN)**: `people, modern machinery, electric lights, sci-fi pipes, chamber turned into a cathedral hall, tiny bell or missing clapper, ladder on the right, brand-new clean gears, warm light flooding the room, blown-out fire, photo, 3D render, nameplate text, watermark`
- **一致性与参考**：无参考图（本图即 `LOC-003` 基准）。钟锤、齿轮、配重与地面绳具位置为后续设局留白；具体机关与人物站位在终局分镜时按定稿补画，但不得移动左梯、中央钟、右后机芯、后方窗四个空间锚点。

#### IMG-006｜关键道具特写｜OBJ-001 停在 3:17 的怀表@V1｜16:9

- **用途 / 瞬间**：右手托表的大特写，作为 `OBJ-001` 的造型基准，同时直接对应 `SHOT-003` 结束定格与 `ANIM-003` 的最终关键帧。
- **构图 / 光色**：微距大特写，略俯视，浅景深；表盘占画面中心偏右并完整清晰；右后暖煤油光打亮黄铜与表盘，冷青轮廓光勾手指；表镜细小水珠不遮读数。
- **必须保留**：3:17（时针刚过 III、分针在 17 分、秒针静止在 12）、云纹表盖、表壳右下缘旧磕痕、蓝钢指针、细黄铜链、墨青袖口 + 灰布衬里。**表盘数字与指针必须由后期矢量/贴图层校正**。
- **中文提示词**：

```text
大特写，沈雾的右手掌心向上托着一只打开的旧黄铜猎表式怀表，腕口露出墨青色短袄袖口与灰布衬里；怀表直径约5厘米，圆形表盖在9点位置铰接、翻向画面左侧，盖面满刻细密云纹，表壳右下缘有一道旧磕痕；象牙白表盘，黑色罗马数字时标，蓝钢时针刚过III、蓝钢分针准确指在17分、细秒针静止在12，清晰停在3:17；细黄铜链从表弓绕到指缝；背景大幅虚化：左上方黑伞边缘与雨丝，右后方暖黄煤油灯光斑，冷青雾气；略俯视，微距特写，浅景深，表盘占据画面中心偏右并完整清晰，手指自然托住表壳，五指结构正确；右后方煤油暖光照亮黄铜表壳与表盘，冷青轮廓光勾手指，表镜有细小水珠但绝不遮挡指针与读数；深青灰、雾白为主，温润黄铜与象牙白为焦点，蓝钢指针为冷色点缀；2D手绘赛璐璐+厚涂背景，深褐墨线，细腻金属与皮肤质感，轻胶片颗粒，黄铜高光柔和；高细节、读数准确、无品牌无多余文字；横版16:9。
```

- **English prompt**：

```text
Extreme close-up: Shen Wu's right palm held upward, cradling an open antique brass hunter pocket watch, the ink-teal jacket cuff and grey lining visible at the wrist. The watch is about 5 cm across, its round cover hinged at 9 o'clock and flipped to the left, densely engraved with fine cloud patterns, a small old dent on the lower-right rim; ivory dial, black Roman numerals, blued-steel hour hand just past III, blued-steel minute hand exactly at 17 minutes, thin blued-steel seconds hand motionless at 12, clearly reading 3:17; a thin brass chain loops from the bow across her fingers. Heavily blurred background: edge of a black umbrella and rain at upper left, a warm kerosene bokeh at rear right, cool teal mist. Slightly high-angle macro close-up, shallow depth of field, the dial centered slightly right and fully crisp, fingers naturally supporting the case with correct anatomy. Warm kerosene light from rear right on the brass case and dial, cool teal rim light on the fingers, tiny water beads on the crystal that never cover the hands or numerals. Deep teal-grey and fog-white palette, warm brass and ivory as focal accents, blued steel as cool accent. 2D hand-drawn cel over painterly background, dark sepia-ink lines, delicate metal and skin textures, fine film grain, soft brass highlights. High detail, accurate time reading, no brand or extra text. Horizontal 16:9.
```

- **负面（中）**：`时间错误/不是3:17，镜像表盘，罗马数字乱码，指针融化/多针，秒针走动，表盖变形或缺失，表壳变银色/塑料金色，云纹消失，右下磕痕消失，错误的手/多余手指，袖口颜色错误（应为墨青+灰衬里），水珠遮住读数，品牌Logo，文字，3D写实渲染，过曝，表盘模糊`
- **Negative (EN)**: `wrong time, not 3:17, mirrored dial, garbled Roman numerals, melted or extra hands, moving seconds hand, deformed or missing cover, silver or plastic-gold case, missing cloud engraving, missing dent on lower-right rim, wrong hand or extra fingers, wrong cuff color, water beads covering the reading, brand logo, text, photorealistic 3D render, overexposure, blurry dial`
- **一致性与参考**：无参考图（本图即怀表基准）。**生成图只作构图、材质与光影参考**：表盘、罗马数字、三根指针与“3:17”读数统一用预制的矢量表盘层替换；`SHOT-003` 定格帧与 `ANIM-003` 后 1.4 秒直接使用替换后的清晰表盘，避免 AI 生成走时错误。

---

## 6. ③ 2D 动画提示词

### 6.1 2D 制作规范

- **项目 / 镜头**：`mist-harbor`｜`SHOT-001–004`｜总时长 20.0s｜16:9｜1920×1080【AI 代定】｜24fps。
- **作画节奏**：角色作画一拍二（12 张/秒）；快速动作、雨滴水珠与光效可一拍一；镜头推拉摇移、云雾、光晕与合成按 24fps；表盘与指针始终由独立矢量层控制，不随一拍二抖动。`SHOT-001/004` 为多层背景 + 环境特效动画；`SHOT-002/003` 为角色作画 + 多层镜头推近/跟移。
- **图层顺序（由后到前）**：① 远景天海/雾 → ② 中景货轮/钟楼/码头建筑 → ③ 雨、雾、水面动态层 → ④ 前景遮挡（缆桩、铁链、伞沿）→ ⑤ 角色阴影与湿地倒影 → ⑥ 角色分层（身体 / 短袄下摆 / 低马尾 / 工具腰包 / 黑伞）→ ⑦ 道具与特效层（怀表、雨珠、灯晕）→ ⑧ 镜头效果（halation、暗角、颗粒）。
- **口型**：开场 20 秒无画内对白；`AUD-001` 为 `SHOT-004` 画外旁白，不对口型；`SHOT-003` 沈雾双唇闭合。
- **通用 2D 负面词**：`换脸，换装，锚点消失或换边，怀表换手/读数错误/秒针走动，伞换手，多余手指，关节反折，滑步，脚底穿地，衣摆/头发无延迟，雨或雾静止，镜头越轴，人物方向反向，照片感，3D CG 质感，风格漂移，文字乱码，水印` / `face swap, outfit change, missing or mirrored anchor, watch switching hands, wrong dial reading, moving seconds hand, umbrella switching hands, extra fingers, broken joints, foot sliding, feet clipping ground, stiff cloth or hair without lag, frozen rain or fog, broken axis, reversed screen direction, photographic look, 3D CG look, style drift, gibberish text, watermark`

### 6.2 动画卡

#### ANIM-001｜SHOT-001 雾港码头·钟楼入画｜2D 环境动画｜5.0s / 120f

- **引用 / 状态**：`LOC-001@V1`、`LOC-002@V1`（远景）；状态：AI 代定。
- **镜头**：低机位大远景，缓慢上摇 0.0–3.4s（缓起—匀速—缓停），3.4–5.0s 固定；2.6s 钟楼入画，不横移、不前推。
- **起始画面（KF1，0f）**：机位贴近湿石与积水，画面下 1/3 为水面倒影与涟漪；上缘露出木栈桥边缘与右侧铁缆桩；钟楼尚未入画。
- **动作过程**：
  - `KF2｜1.6s（38f）`：镜头上摇经过木栈桥与铁缆桩，右侧煤油风灯进入中景，左侧货轮剪影与舷灯完整出现；水面倒影随镜头下移。
  - `KF3｜2.6s（62f）`：雾层短暂退开，右后方高坡钟楼尖顶与塔身上段进入右上三分线；塔基仍被雾吞没，钟面不可辨。
  - `KF4｜3.4s（82f）`：构图停稳；风灯在 1.2s 与 3.8s 各轻闪一次；雾重新合拢半层，塔身保持可读；5.0s 保持一息。
- **结束画面（KF5，120f）**：钟楼位于右上三分线，栈桥风灯在右中景，左侧货轮剪影与湿反光稳定；画面留有切到人物的呼吸空间。
- **光影 / 环境循环**：冷青月光与雾散光为底；右侧风灯、左侧舷灯为暖点；远景雾 120f 循环、近景雾 96f 循环、雨 36f 循环（左上→右下）、水纹 48f 循环、风灯 24f 循环；雨雾循环全部解耦，不随镜头速度改变相位。
- **2D 帧法 / 图层**：三层视差——远景雾/天最慢，中景货轮/钟楼次之，前景栈桥/缆桩/风灯最快；雨分远、中、近三层，近层可轻微虚化；风灯闪烁只改发光层，不重画整张背景。
- **音效接口**：`SFX-001` 船笛 1.0–3.8s；2.6s 钟楼入画对应 `BGM-001` 泛音叠入；4.7s 伞雨/脚步作 J-cut 前探；5.0s 硬切 `SHOT-002`。
- **中文提示词**：

```text
5秒，2D手绘赛璐璐 + 厚涂背景环境动画，24fps，16:9，民国雾港码头夜雾。起始：低机位贴近湿石与积水，画面下方是水面倒影，木栈桥自左下向中景延伸，左侧停泊熄灯的蒸汽货轮剪影与零星暗暖舷灯，右侧铁缆桩旁一盏煤油风灯轻闪；镜头平稳缓慢上摇，1.6秒时栈桥与风灯完整入画，2.6秒雾短暂散开，右后方高坡上的青灰砖石钟楼露出尖顶与上段，塔基被浓雾吞没，钟面不可读；3.4秒镜头停稳，风灯轻闪一次，雾重新合拢半层。环境：细雨自左上斜向右下，远雾与近雾分层缓慢横移，水面涟漪晃动倒影，缆绳轻摆，货轮薄烟向右缓飘。低机位略仰，冷青月光与雾散光为底，风灯与舷灯为暖黄点光，水面拉长倒影，厚涂背景带柔和高光光晕、轻胶片颗粒，暗部保留层次。结束：钟楼在右上三分线，风灯在右中景，画面停稳；无人物、无清晰钟面读数、无文字水印。
```

- **English prompt**：

```text
5-second 2D hand-drawn cel-style environment animation with painterly gouache backgrounds, 24fps, 16:9, a Republic-era harbor quay at night in dense fog. Start: a low camera close to wet stone and shallow puddles, water reflections filling the lower third, a wooden pier leading from lower left toward midground, a dark moored steam freighter with a few dim warm portholes on the left, a kerosene storm lantern flickering beside iron bollards on the right. The camera tilts up smoothly and slowly: at 1.6s the pier and lantern are fully in frame; at 2.6s the fog briefly thins to reveal the pointed roof and upper shaft of a grey-blue stone bell tower on high ground at rear right, its base swallowed by mist and its clock face unreadable; at 3.4s the tilt settles, the lantern flickers once, and fog half-closes again. Environment: fine rain slanting from upper left to lower right, separate far and near fog layers drifting slowly sideways, ripples wobbling the reflections, mooring ropes swaying, a thin wisp of funnel smoke drifting right. Low-angle wide shot, cool teal moonlight and fog scatter with small warm amber lantern and porthole accents, long wet reflections, painterly gouache textures, soft halation on lights, fine film grain, open shadows. End: tower on the upper-right third, lantern at right midground, frame settled; no people, no readable clock time, no text or watermark.
```

- **负面**：`人物，钟面指针清晰/显示3:17，白天，现代港口/集装箱/霓虹灯，镜头横移或推近，手持晃动，风灯爆闪，雾静止，雨从右下往左上，水面无涟漪，3D渲染，照片感，文字，水印`
- **Negative (EN)**: `people, readable clock hands or 3:17 on the tower, daytime, modern port, containers, neon, sideways pan or push-in, handheld shake, strobing lantern, frozen fog, rain falling upward or from right to left, still water without ripples, 3D render, photo look, text, watermark`
- **连续性**：塔基始终入雾、钟面始终不可读；左船右灯、栈桥左下→右中；冷青底 + 暖点；结尾构图直接供 `SHOT-004` 保持“同一座塔、同一侧暖窗”的方位。

#### ANIM-002｜SHOT-002 沈雾过码头｜2D 角色动画｜4.0s / 96f

- **引用 / 状态**：`CHAR-001@V1`、`LOC-001@V1`、`OBJ-001`（仅左胸表链可见，未取出）。
- **循环**：步行循环 36f（两步，一拍二，首尾相位相接）；本镜完成 4 次落脚后进入单次收势，后半段不循环。
- **起始姿态（KF1，0–7f）**：沈雾从画左入画；左脚在前脚掌着地，右臂自然垂在右侧工具腰包旁，左手握黑伞伞柄、左肩微靠，伞面向左上微倾；躯干微前倾约 5°，视线看右前方。
- **动作过程**：
  - `KF2｜7f（0.29s）`：左脚全掌承重，身体最低点，右腿折叠前摆；短袄下摆与低马尾刚开始滞后。
  - `KF3｜25f（1.04s）`：右脚落在左前方，左臂保持持伞、右臂小幅后摆；工具腰包与黄铜放大镜轻碰。
  - `KF4｜43f（1.79s）`：左脚再次落脚，进入右侧风灯暖光区；暖光从伞沿滑到右脸、短袄肩线与齿轮发簪，发簪闪一下。
  - `KF5｜61f（2.54s）`：右脚第 4 次落脚，步幅收小；身体重心微后移开始减速；伞面回正，发丝与衣摆晚 2 帧跟随。
  - `KF6｜76f（3.17s）`：左脚并步，湿石上轻轻一擦停稳；肩先沉、头稍低，视线从右前方收回到左胸方向。
  - `KF7｜78–96f（3.25–4.0s）`：右手离开腰包，沿身体前侧横过，肘部弯起，指尖伸向左胸斜襟内袋口；4.0s 指尖触袋口，左肩仍稳靠伞柄。
- **结束姿态（96f）**：双脚并稳站在右侧风灯下，右脚略前、左脚并拢；左手仍握黑伞，伞面垂直稍靠左肩；右手指尖搭在左胸内袋口；头微低、视线落向袋口，双唇闭合，为 `SHOT-003` 起幅蓄势。
- **表情 / 肢体**：眼睑平静，眉平，经过风灯时眉心极轻收一下；步态稳、步幅中等，重心上下约半个头身之间，不滑步、不弹跳；右手动作路径清楚：腰包旁 → 身前弧线 → 袋口。
- **服装 / 头发 / 道具**：墨青短袄下摆、低马尾发丝与工具腰包比躯干晚 1–2 帧，黄铜齿轮发簪固定发间、随头部转动并反光；腰包内黄铜放大镜与镊子轻碰；左胸黄铜表链在停步时轻晃 2 帧后贴回短袄；黑伞全程左手，伞沿在眼睛上方，不遮脸；右手不持物。
- **环境 / 光影**：湿石反光，雨丝左上→右下；远景雾、货轮、栈桥多层视差；右侧风灯在 1.8–2.8s 成为主光，停步后回到右后轮廓光；冷青雾光勾背，墨青短袄保持青绿可辨，不沉成黑色。
- **镜头 / 景别**：全景，侧面平视；侧向跟移，与人物同速向右；人物保持画面左中三分线，右侧留出前进空间；3.2–4.0s 镜头随人物减速停稳，不越轴、不切镜。
- **2D 帧法**：角色一拍二；步行两相位一循环（接触—下压—经过—上升），本镜取 4 次落脚；收势为单次作画；伞面雨点、地面水花为独立 24fps 特效层；背景平移分三层视差。
- **音效接口**：`SFX-002` 落脚 05.30、06.05、06.80、07.55s；并步轻擦 08.15s；伞雨持续；4.0s 右手触袋口的衣料摩擦极轻，让位于下一镜开盖声。
- **中文提示词**：

```text
4秒，2D手绘赛璐璐角色动画，24fps，16:9，民国雾港码头夜雾。沈雾：26岁清瘦女性修钟匠，右眼尾下方小痣，乌黑低马尾配小黄铜齿轮发簪，墨青色立领斜襟短袄、卷袖露灰衬里，炭黑长裤、黑短靴，深褐皮革工具腰包，左胸垂黄铜怀表链。起始：她从画左入画，左脚在前，左手握黑伞、左肩微靠，右手垂在右侧工具腰包旁，视线看右前方。动作：以一拍二步行循环向左至右走4步，第7、25、43、61帧落脚，步幅稳；经过右侧风灯时暖光扫过右脸、肩线与发簪，短袄下摆、低马尾与腰包晚1至2帧摆动；第76帧并步在湿石轻擦停稳，右手离开腰包、横过身前伸向左胸内袋口，第96帧指尖触袋口、视线下垂。镜头：全景侧面平视，侧向跟移与人物同速向右，3.2至4.0秒随她减速停稳，人物留在画面左中三分线，右侧留行走空间，不越轴。环境：细雨自左上斜向右下，湿石反光，风灯暖光与冷青雾光对比，远景货轮、栈桥、雾层多层视差。结束：沈雾停在风灯下，右手触左胸袋口，左手仍持伞，双唇闭合；不改装、不换手、不滑步、无文字水印。
```

- **English prompt**：

```text
4-second 2D hand-drawn cel character animation, 24fps, 16:9, a Republic-era harbor quay at night in fog and drizzle. Shen Wu: a lean 26-year-old woman watchmaker with a small mole below the outer corner of her right eye, black hair in a low ponytail with a small brass gear hairpin, ink-teal stand-collar cross-buttoned short jacket with rolled sleeves over grey lining, charcoal trousers, black ankle boots, dark brown leather tool belt, brass pocket-watch chain at her left breast. Start: she enters from frame left, left foot forward, left hand holding a black umbrella resting lightly against her left shoulder, right hand relaxed beside her tool belt, gazing ahead right. Action: she walks left to right in a 1s2 walk cycle, four foot contacts on frames 7, 25, 43 and 61; as she passes the right-side kerosene lantern, warm light sweeps across her right cheek, shoulder and hairpin; jacket hem, low ponytail and tool belt lag one to two frames; on frame 76 she closes her feet with a soft scuff on wet stone, then her right hand leaves the belt, crosses her body and reaches for her left inner breast pocket, fingertips touching the pocket edge on frame 96 as her gaze drops. Camera: side-view full shot, tracking right at her walking speed, decelerating to a stop from 3.2 to 4.0s, keeping her on the left-center third with space ahead, no axis break. Environment: fine rain slanting from upper left to lower right, wet stone reflections, warm lantern against cool teal fog, layered parallax of freighter, pier and fog. End: she stands under the lantern, right fingertips at her left breast pocket, left hand still holding the umbrella, lips closed; no outfit change, no hand switching, no foot sliding, no text or watermark.
```

- **负面**：`换装，痣消失或换边，发簪消失，短袄变黑/变艳蓝，腰包或表链消失，伞换到右手，右手拿表，高马尾/披发，步态滑步/弹跳，人物向右→左，越轴，伞遮住整张脸，雨停，额外路人抢焦，暖光过曝，3D渲染，文字，水印`
- **Negative (EN)**: `outfit change, missing or mirrored mole, missing hairpin, jacket black or bright blue, missing tool belt or watch chain, umbrella switched to right hand, watch already in right hand, high ponytail or loose hair, sliding or bouncy walk, walking right to left, broken axis, umbrella covering her face, rain stopping, distracting extra pedestrians, overexposed lantern, 3D render, text, watermark`
- **连续性**：起幅从画左入画、全程左→右；结束姿态的右手袋口位置、右脚略前、双脚并稳、左手持伞与视线方向，必须原样交给 `ANIM-003` 起幅；左胸表链位置不变。

#### ANIM-003｜SHOT-003 取表·开盖·停在 3:17｜2D 角色 + 道具 + 推镜｜5.0s / 120f

- **引用 / 状态**：`CHAR-001@V1`、`LOC-001@V1`、`OBJ-001@V1`；状态：AI 代定；表盘读数为后期矢量层。
- **循环**：否，单次动作；结束停在表盘定格。
- **起始姿态（KF1，0f）**：中近景，3/4 正面、面朝画右；右手指尖搭在左胸内袋口，右肘弯；左手在画左上方握黑伞柄、左肩微靠；头微低，视线落在左胸；双唇闭合。
- **动作过程**：
  - `KF2｜0–14f（0.0–0.6s）`：预备——右手指探入袋口，肩微沉，黄铜链轻晃；镜头极缓轻推。
  - `KF3｜14–34f（0.6–1.4s）`：右手将闭合的黄铜怀表自袋中带出，链子从斜襟扣间滑出并拉直，1.1s（00:10.1）链碰一声；右掌托住表身，手背朝下，表盖仍闭合。
  - `KF4｜34–46f（约 1.4–1.9s）`：右手拇指压住表盖边缘，在 9 点铰链对侧拨开；表盖沿左侧弧线翻开约 100°，盖面云纹朝向镜头左上；1.9s（00:10.9）开盖「咔」；翻盖有 2 帧过冲回弹。
  - `KF5｜46–60f（1.9–2.5s）`：右腕抬至胸前，怀表正面朝向镜头；头微低，眼睑下垂看表，眉心轻收、嘴唇抿紧；镜头开始持续推近。
  - `KF6｜60–86f（2.5–3.6s）`：镜头 2.0s 起加速推近，至 86f（00:12.58）表盘占画面中心偏右；背景风灯虚化成大块暖色光斑，伞沿滑出左上画外；右手拇指滑到表壳下缘、避开右下缘磕痕；3.6s（00:12.6）表内齿轮极轻一声「嗒…」卡住即止。
  - `KF7｜86–120f（3.6–5.0s）`：大特写定格在 3:17；秒针静止在 12；右拇指不动；13.0–13.8s 一滴雨珠沿表镜左侧弧面滑下，不遮指针与罗马数字；呼吸只带动袖口与伞沿极轻起伏，右手与表盘保持稳定，矢量指针全程不动。
- **结束画面（120f）**：象牙白表盘占画面中心偏右，清晰显示 3:17；黄铜云纹表盖翻在画面左上，右下缘旧磕痕可见；墨青袖口与灰布衬里在左下角，黑伞虚化边在左上角，右后方暖灯光斑与冷青雾虚化。
- **表情 / 口型**：平静警觉 → 眉心轻收、眼睑微垂、嘴唇抿紧、下颌略绷；无台词，双唇始终闭合，不做口型。
- **手部 / 道具接触**：怀表自 1.2s 起始终在右手；左胸链自袋口滑出后绕在右手虎口与表弓间；左拇指不参与开盖；表盖铰接在 9 点，翻开方向固定为画面左上；右拇指拨盖后滑到表壳下缘，不遮表盘也不遮右下缘旧磕痕；无换手、无穿模。
- **镜头 / 景别**：中近景 → 大特写；一个连续推近镜头：0.0–2.0s 极缓，2.0–3.6s 加速并缓停，3.6–5.0s 固定；推近时背景视差大于人物，前景伞沿先虚化再滑出画外；机位保持人物右前方同一侧，不越轴。
- **光影 / 分层**：右侧煤油暖灯为主光，打亮右手、表壳与下半张脸；冷青雾光补左侧；表盘保持干净象牙白，不被暖光染成土黄。分层：背景风灯/雾 → 雨层 → 伞沿前景 → 人物身体 → 右手与表壳 → 矢量表盘层 → 雨珠/高光层 → 镜头颗粒/暗角。
- **2D 帧法**：角色一拍二；开盖 12f 内插 5 张中间帧 + 2 帧过冲；镜头推近在合成层按 24fps 插值；表盘、罗马数字、三根指针为矢量/贴图独立层，不随角色作画抖动；雨珠在表镜上单独作画 6–8 张，滑落一拍一；表内无滴答动画（指针全程静止）。
- **音效接口**：`SFX-003` 链碰 10.1s、开盖 10.9s（与 KF4 同帧）；`SFX-004` 12.6s 卡住齿轮（与表盘定格同帧，仅一声、无后续滴答）；`AMB-001` 推近后转为伞面细雨；`BGM-001` 12.6s 掐断；13.9s `SFX-005` 前探。
- **中文提示词**：

```text
5秒，2D手绘赛璐璐角色+厚涂背景动画，24fps，16:9，民国雾港码头夜雾。沈雾：右眼尾下方小痣，低马尾配黄铜齿轮发簪，墨青立领斜襟短袄、卷袖露灰衬里，左胸黄铜表链，深褐工具腰包。起始：中近景，3/4正面朝画右，左手在左上握黑伞、左肩微靠，右手在左胸内袋口，视线下垂。动作：0至0.6秒手指探袋；0.6至1.4秒右手掏出闭合的黄铜猎表式怀表，黄铜链滑出；1.4至1.9秒右拇指在9点铰链对侧拨开云纹表盖，表盖翻向画面左上，1.9秒「咔」；1.9至3.6秒右腕抬至胸前，低头看表，眉心轻收、嘴唇抿紧，镜头从极缓到加速持续推近至表盘；3.6至5.0秒大特写定格，象牙白表盘、黑色罗马数字、蓝钢时针刚过III、分针指17分、秒针静止在12，清晰停在3:17，右拇指稳在表壳下缘、露出右下缘旧磕痕且不遮表盘，13.0至13.8秒一滴雨珠沿表镜左侧滑下但不遮读数。怀表始终在右手，表盖翻在左上，左手不参与开盖；右侧煤油暖光打亮表壳与下半张脸，冷青雾光补左，背景风灯虚化成暖色光斑，表盘保持干净象牙白。无画内对白、双唇闭合、无秒针走动、无滴答声、无文字水印。
```

- **English prompt**：

```text
5-second 2D hand-drawn cel character animation with painterly backgrounds, 24fps, 16:9, a Republic-era harbor quay at night in fog. Shen Wu: small mole below the outer corner of her right eye, low ponytail with brass gear hairpin, ink-teal stand-collar jacket with rolled sleeves over grey lining, brass pocket-watch chain at her left breast, dark brown tool belt. Start: medium close-up, three-quarter front facing screen right, left hand holding the black umbrella at upper left with her left shoulder resting against it, right fingertips at her left inner breast pocket, gaze lowered. Action: 0–0.6s fingers slip into the pocket; 0.6–1.4s the right hand draws out a closed brass hunter pocket watch, its brass chain sliding free; 1.4–1.9s her right thumb flips open the cloud-engraved cover at the side opposite the 9 o'clock hinge, the cover swinging to upper left with a soft click at 1.9s; 1.9–3.6s she raises her wrist to chest height and looks down, brows tightening slightly, lips pressed, as the camera pushes continuously from very slow to a faster move into the dial; 3.6–5.0s extreme close-up holds on the ivory dial with black Roman numerals, blued-steel hour hand just past III, minute hand at 17, thin seconds hand motionless at 12, clearly reading 3:17, her right thumb steady on the bottom rim, leaving the small dent on the lower-right rim visible and never covering the dial, a single raindrop sliding down the left side of the crystal from 13.0 to 13.8s without covering the reading. The watch stays in her right hand throughout, the cover flips to upper left, her left hand never helps open it; warm kerosene light from rear right models the brass and lower face, cool teal fill from left, the background lantern melting into a warm bokeh, the dial remaining clean ivory. No on-screen dialogue, lips closed, seconds hand never moves, no ticking sound, no text or watermark.
```

- **负面**：`怀表换手，左手开盖，表盘镜像或变形，读数不是3:17，秒针走动，多余指针，表盖双开/翻错方向，表壳变银色，云纹/右下磕痕消失，右手多指/缺指，袖口变白/失去灰衬里，伞消失，黑伞换手，水珠遮住读数，镜头中途切镜，背景风灯过曝，表盘染黄发脏，3D渲染，文字，水印`
- **Negative (EN)**: `watch switching hands, left hand opening the watch, mirrored or warped dial, wrong time, moving seconds hand, extra hands, double cover or cover flipping the wrong way, silver case, missing cloud engraving or lower-right dent, extra or missing fingers on right hand, cuff turning white or losing grey lining, umbrella missing or switched hands, water beads covering the dial reading, mid-shot cut, blown-out background lantern, dirty yellow dial, 3D render, text, watermark`
- **连续性**：起幅右手袋口、左手持伞、视线下垂 = `ANIM-002` 结束帧；结束帧表盘 3:17 与 `IMG-006` 替换矢量层一致；伞沿/暖灯位与 `SHOT-002` 同一右侧灯位；镜头不越轴。

#### ANIM-004｜SHOT-004 雾中钟楼·暖窗被吞｜2D 环境 + 光效动画｜6.0s / 144f

- **引用 / 状态**：`LOC-002@V1`；状态：AI 代定；片名不进入生成画面。
- **循环**：环境层循环——远雾 120f、近雾 96f、雨 36f、前景薄雾 120f、湿石反光 48f；百叶与暖窗为单次关键帧，不循环。
- **镜头**：大远景，低机位仰拍；固定机位缓慢前推 0.0–5.2s，5.2–6.0s 停稳；不手持、不摇镜。
- **起始画面（KF1，0f）**：钟楼在画面右三分线，尖顶入湿雾，塔基完全隐没；钟面被雾与仰角遮住，不可读；钟室木百叶全暗；雨丝斜落，远雾慢移。
- **动作过程**：
  - `KF2｜0–76f（0.0–3.17s）`：镜头匀速前推，塔身占比缓缓增加；雨与雾层持续，石墙湿冷高光稳定；画面保持克制，无镜头震动。
  - `KF3｜76–82f（3.17–3.42s，17.17–17.42s）`：钟室层一块破损木百叶被风顶开约一掌宽的缝，轻碰一下，缝隙保持半开，钟室内部仍暗。
  - `KF4｜82–106f（3.42–4.42s，17.42–18.42s）`：百叶缝里透出一线极淡的煤油暖光，轻闪两下；暖光只染亮窗缝周围一小圈木框与湿雾，不照亮整座塔；镜头在 5.2s（125f）前缓停。
  - `KF5｜106–144f（4.42–6.0s，18.42–20.0s）`：一团近景浓雾自左向右横过钟室，暖光被完全吞没；塔身回到冷青剪影；画面在 19.4–20.0s 压暗，让已叠加的片名更清晰并淡出。
- **结束画面（144f）**：钟楼停在右三分线，钟室全暗，雾团合拢，画面末 0.6s 压暗至近黑；片名《雾港钟声》由后期在 18.2–19.8s 叠加，不烘焙进动画。
- **光影 / 环境循环**：冷青月光/雾散光为底；暖窗为唯一暖点，只在 17.42–18.42s 可见；钟面永不出现可读时间；雨丝左上→右下；百叶与暖窗动画独立于雾循环；暖光熄灭用“雾遮挡 + 光量降为零”两层完成，不做突兀关灯。
- **2D 帧法 / 图层**：背景塔身一层；钟室百叶 + 窗内暖光分层；远景雾、中景雾、近景浓雾三层；雨三层；前景湿石反光与模糊缆绳剪影一层；halation、暗角、颗粒置顶；前推为多层不同速率的合成缩放，塔身层缩放略小于前景。
- **音效接口**：`SFX-005` 钟声 13.9s 起音（与切镜同拍，长尾至约 18.5s）；`AUD-001` 15.2–18.9s；`SFX-006` 百叶轻碰 17.20–17.55s（与 KF3 同帧，极轻）；`BGM-001` 让位旁白，19.5s 渐弱；20.0s 收尾。
- **中文提示词**：

```text
6秒，2D手绘厚涂背景环境+光效动画，24fps，16:9，民国雾港钟楼外景夜雾。起始：低机位仰拍，青灰条石与灰褐旧砖砌成的高耸钟楼占据画面右三分线，尖坡钟顶伸入湿雾，塔基完全隐没浓雾，高处深色钟面被雾半遮、指针不可读；钟室层破损木百叶全暗，雨丝自左上斜落，雾层缓慢横移。镜头：固定低机位持续缓慢前推0至5.2秒，塔身缓缓压近，5.2至6.0秒停稳，不手持不摇镜。动作：约3.2至3.4秒钟室一块木百叶被风顶开一道约一掌宽的缝，轻碰一下后保持半开，钟室内部仍暗；3.4至4.4秒缝中透出一线极淡的煤油暖光，轻闪两下，只染亮窗缝周围一小圈木框与湿雾，不照亮整塔；4.4至6.0秒一团近景浓雾自左向右横过钟室，把暖光完全吞没，塔身回到冷青剪影，末0.6秒画面压暗。环境：雨、远雾、近雾、前景薄雾分层按不同速度循环，湿石与栈桥边缘有冷反光；冷青月光与雾散光为主，钟室暖窗为唯一暖点。厚涂石墙与雾面笔触，深褐墨线勾结构，柔和高光光晕，轻胶片颗粒，暗部保留层次；无人物、无闪电、无清晰钟面读数、无文字水印。
```

- **English prompt**：

```text
6-second 2D hand-painted gouache environment and light animation, 24fps, 16:9, exterior of the Mist Harbor bell tower at night in dense fog and rain. Start: low-angle upward shot; a tall tower of grey-blue stone and weathered grey-brown brick occupies the right third, its pointed roof reaching into wet mist, its base completely lost in fog, a dark clock face half-veiled and unreadable; the belfry's broken wooden louver slats are fully dark; rain slants from upper left, fog layers drift slowly. Camera: fixed low angle, a continuous slow push-in from 0 to 5.2s as the tower gently grows, settling from 5.2 to 6.0s; no handheld shake, no pan. Action: around 3.2–3.4s one wooden louver slat at the belfry is nudged open by wind into a palm-wide gap, taps once and stays ajar, the chamber still dark; from 3.4 to 4.4s a very faint thread of warm kerosene light appears through the gap, flickers twice, touching only a small ring of wood frame and wet mist, never lighting the whole tower; from 4.4 to 6.0s a bank of near fog drifts from left to right across the belfry and swallows the warm light completely, returning the tower to a cold teal silhouette, with the picture dimming over the final 0.6s. Environment: rain, far fog, mid fog and foreground mist loop at different speeds; cold reflections on wet stone and a sliver of pier edge. Cool teal moonlight and fog scatter as key, the belfry window as the only warm point. Painterly stone and mist, dark sepia structural lines, soft halation, fine film grain, open shadows; no people, no lightning, no readable clock time, no text or watermark.
```

- **负面**：`钟面出现清晰指针/3:17，暖窗过亮像探照灯或持续到结尾，暖光铺满塔身，百叶提前打开、自行大开或暖光出现前就合死，雾静止，闪电，人物剪影，钟锤摆动，镜头急推/手持晃动/横摇，塔在左侧，现代钟楼，3D渲染，照片感，画面内生成文字，水印`
- **Negative (EN)**: `readable clock hands or 3:17 on the tower, belfry light blazing like a searchlight or staying on to the end, warm light flooding the tower, louver opening early, swinging wide open, or snapping shut before the light appears, frozen fog, lightning, human silhouette, swinging bell, snap zoom, handheld shake or pan, tower on the left, modern tower, 3D render, photo look, generated text, watermark`
- **连续性**：塔身、暖窗位与 `IMG-004` 一致；塔基始终入雾、钟面始终不可读；暖窗 17.42–18.42s 只出现 1 秒；风向雨向与 `ANIM-001` 一致；片名与旁白字幕均为后期，不在动画内生成。

---

## 7. ④ 配音与音效设计

> 本节仅沿用定稿事实（沈雾、雾港码头、钟楼、3:17 怀表、终局钟楼设局）；声线细节、开场旁白句、具体音效点、配乐与伏笔回收方式均为【AI 代定】，旁白句可整句删除而不影响画面与时长。

### 7.1 声线档案

| 声线 ID | 角色 | 音区 / 音色 | 年龄感 / 口音 | 语速 / 节奏 | 音量 / 气息 | 说话习惯 | 禁止 | 状态 |
|---|---|---|---|---|---|---|---|---|
| `VOICE-001` | 沈雾（CHAR-001） | 中低音区女声，清冷、微哑、干净，不甜 | 20 代中后段；普通话，无地方口音 | 中慢，约 3.2–4.8 字/秒（叙述常取 3.2–4.2；短句略快、关键词放慢）；克制时停顿 0.3–0.5s | 中低音量，气息稳而克制，句尾收短 | 少语气词；对养父说话更慢更低；旁白像压住情绪的回望 | 播音腔、甜妹音、少女感、夸张哭腔、气声过重 | AI 代定 |
| `VOICE-002` | 养父（CHAR-002） | 偏低男声，温和、干、略带气声 | 50 代中后段；普通话，语速从容 | 慢，约 3.0–3.5 字/秒，句间留白多 | 中低音量，越平静越有压迫 | 句尾下沉，不靠提高音量压人；训诫口吻而非咆哮 | 油滑、尖锐反派腔、嘶吼、播音腔 | AI 代定 |

> 区分度：沈雾与养父在音区（中低女声 / 低男声）、语速（中慢 / 慢）、气息（干净克制 / 干而带气声）三项明显不同。养父在本 20 秒段无台词；`VOICE-002` 作为全片配音基准，终局台词按定稿录制，不改成嘶吼型反派。

### 7.2 旁白卡

#### AUD-001｜旁白（画外）｜沈雾｜SHOT-004｜AI 代定

- **类型**：旁白 VO（画外，沈雾本人回望式；不对口型）｜**声线**：`VOICE-001`｜**对应画面**：`SHOT-004` 00:14.0–00:20.0
- **起止时间**：00:15.2–00:18.9（3.7s，估算；实际配音后按实测回填字幕与闪避点）｜**字数**：10 字（不含标点）｜**语速**：约 3.3 字/秒（含停顿有效语速约 2.7 字/秒）
- **台词**：

```text
他们都说，那晚的钟，
〔停 0.5 秒〕
没响。
```

- **时间分配（估算）**：15.20–16.05「他们都说」（短句略快）→ 16.05–16.15 轻换气 → 16.15–17.05「那晚的钟」→ 17.05–17.55 停顿 0.5s（`SFX-006` 百叶轻碰落在 17.20–17.55s 停顿内）→ 17.55–18.45「没响」（放慢、下沉）→ 18.45–18.90 收气余量。
- **配音提示词（中）**：`青年女性，中低音区，清冷、微哑、干净；情绪克制、冷、压住，不卖惨；语速中慢；重音在「都说」与「没响」；「钟」后停顿半拍（0.5秒），「没响」两个字放慢、下沉并收住，句尾不上扬；音量中低，气息贴耳但不虚；对象：像对观众，也像对一件旧事；总长约3.7秒；禁止播音腔、哭腔、拖长尾音、过度气声。`
- **Voice prompt (EN)**: `Low-mid female voice, cool, slightly husky, clean; restrained, cold, holding emotion back, not mournful; slow-to-medium pace; stress "都说" and "没响"; pause half a beat (0.5s) after "钟"; slow down and drop on "没响", no upward ending; low-mid volume, intimate controlled breath; about 3.7 seconds; no announcer tone, no crying, no drawn-out tail, no breathy excess.`
- **口型 / 画面同步**：`SHOT-004` 沈雾不在画内，无口型；`SHOT-003` 她双唇闭合。旁白出现规则：全片仅章首/章尾或关键转场使用，不复述画面；本段仅此一句，可删。
- **工具槽位（需核对）**：语速/停顿标记/情绪强度/参考声线是否支持按实际 TTS 或配音工具文档填入，不写伪参数。

### 7.3 环境声、音效、伏笔声与音乐

#### 环境声与音效表

| ID | 类型 | 触发画面 / 时间码 | 声音描述（材质 / 轻重 / 方位） | 时长 / 尾音 | 与对白 / 音乐关系 | 备注 / 伏笔 |
|---|---|---|---|---|---|---|
| `AMB-001` | 环境声床 | 全段 00:00.0–00:20.0 | 雾港码头夜雾基底：轻浪拍木桩、细雨打湿石面、穿缆绳的风、远处船体低鸣；`SHOT-003` 推近后转为伞面细雨近声，`SHOT-004` 风压渐强、高频收暗 | 20.0s 持续，尾音随画面淡出 | 旁白时降为衬底；12.6–13.9s 成为唯一持续声 | 全片码头母题；与 `LOC-001` 绑定 |
| `SFX-001` | 场景声 | `SHOT-001` 00:01.0–00:03.8 | 远处蒸汽货轮低鸣：起音缓、偏左前方，被雾压闷，带一点船体共鸣 | 2.8s + 约 0.8s 余音 | 船笛响起时低频弦乐在其下进入，不相撞；为 4.7s 的脚步 J-cut 让路 | 建立“雾港”空间尺度 |
| `SFX-002` | 动作声 / 伞雨 | `SHOT-002` 00:05.0–00:09.0 | 黑布伞面细雨点；湿石脚步 4 步：05.30、06.05、06.80、07.55s，鞋底带水声，方向左→右；08.15s 并步轻擦；衣料与工具腰包极轻皮件/金属声 | 4.0s；每步尾音约 0.15s | 与步相位同帧（容差 ±1–2 帧）；音乐不逐步打点 | 步速稳、不拖沓；停步后留 0.5s 让开盖声进入 |
| `SFX-003` | 道具声 | `SHOT-003` 00:10.1–00:11.2 | 黄铜链轻碰 00:10.1s；拇指拨开表盖「咔」00:10.90s（与 KF4 同帧）；干脆、近、干、小 | 链碰 0.25s；开盖 0.2s + 0.25s 尾音 | 在音乐抽薄处清晰可闻；落在人物右侧/画面中心偏右 | 表盖声必须干，不做夸张金属回响 |
| `SFX-004` | 道具声 / 伏笔 | `SHOT-003` 00:12.60–00:13.00 | 表壳内极轻一声「嗒…」像擒纵轮咬住即止，随后**完全无滴答** | 0.4s，尾音骤断 | 与 `BGM-001` 掐断同帧；之后只余伞雨与低频 | **FS-001 停在 3:17 的怀表**；本段此后不得补滴答，终局按 FS-001 二选一回收 |
| `SFX-005` | 场景声 / 伏笔 | 00:13.90–00:18.50（`SHOT-003` 末 0.1s 前探，`SHOT-004` 起音） | 单声低频青铜钟「当——」，被雾压闷、略微失谐，远而重；起音 0.15s，衰减约 4.5s | 4.6s 长尾 | 与 `BGM-001` 低音簇同起；`AUD-001` 进入时余音退到底层 | **FS-002 雾中钟声**；只敲一下，不连敲，不教堂式齐鸣 |
| `SFX-006` | 细节声 | `SHOT-004` 00:17.20–00:17.55 | 远处钟室破损木百叶被风顶开、轻碰一下的「嗒/吱」，极轻，右后方 | 0.35s | 落在旁白「钟」后的 0.5s 停顿内，不抢字 | 暗示钟室内有人或有风【AI 代定，可只保留风声】；可作为养父在钟室的早期听觉伏笔 |

#### 伏笔声登记

| 伏笔 ID | 声音母题 | 埋设 | 全片回收方向（具体按定稿机关核对） |
|---|---|---|---|
| `FS-001` | 怀表：擒纵咬住一声，随后没有滴答 | `SHOT-003` 00:12.6 | 终局设局时再出现：以“缺滴答”作为识破/证物节拍，或在设局触发点第一次响起；二选一，按定稿确定，不即兴加滴答 |
| `FS-002` | 钟声：单声闷钟，雾中一响 | `SHOT-004` 00:13.9（与“那晚的钟没响”旁白形成对位） | 终局钟楼设局时，钟声从环境声变成行动信号/揭穿节拍；开场只一下，回收时可变化节奏但保持同一青铜音色 |

#### 音乐 brief｜BGM-001

- **编号 / 用途 / 时长**：`BGM-001`｜20 秒开场版｜00:00.0–00:20.0｜剪辑点以 `SHOT-001–004` 同步点为准
- **风格 / 类型**：民国悬疑室内乐、新古典悬疑；冷、克制、留白，不做满编管弦
- **主奏乐器 / 音色**：低音提琴长弓、大提琴泛音、旧簧风琴持续音、极轻金属擒纵质感、低音弦乐簇；不写合成器主旋律
- **速度感 / 调性**：慢板（参考约 60 BPM，仅作感觉，不是工具参数）；D 小调，加入二度/四度悬置
- **核心动机**：“3·17”动机——低音区三连音后接一个悬空长泛音，只作氛围种子，不在 20 秒内展开成完整旋律
- **情绪曲线**：0.0–1.5s 低频雾起、几乎听不见旋律 → 1.0–5.0s 低音提琴与旧簧风琴缓缓展开，2.6s 钟楼入画叠一层高泛音 → 5.0–9.0s 低调行进脉冲，不逐步打点 → 9.0–12.6s 抽薄为单音长泛音 + 极轻擒纵细响 → **12.6s 完全掐断，只留伞雨与低频** → 13.9–15.2s 钟声 + 低音簇 → 15.2–18.9s 让位旁白，退为衬底 → 18.9–20.0s 悬置和弦不解决，渐弱收束
- **关键同步点**：12.60s 与 `SFX-004` 同帧掐断；13.90s 钟声/低音簇；15.20s 旁白进入并压低音乐；18.90s 旁白收后音乐轻回；19.50s 开始淡出；19.50–20.00s 音乐退尽，最后 0.4–0.5s 只留风雨环境尾音
- **音乐提示词（工具中立）**：

```text
20秒，慢板民国悬疑室内乐。开篇低频弦乐与旧簧风琴在雾中渐入，低音提琴长弓托底；中段只留稀疏大提琴泛音与极轻金属擒纵质感，5.0至9.0秒有低调行进脉冲但不逐步打点；12.6秒所有音乐骤然收干，只余雨声；13.9秒一记低沉闷钟与低音弦乐簇拥入；15.2至18.9秒音乐退为衬底，让出清冷女声旁白；结尾悬置和弦不解决，随风雨渐弱。D小调，冷、克制、留白，无人声歌词、无密集鼓点、无恐怖片式尖啸。
```

- **禁止**：人声歌词、励志大调、密集鼓点、恐怖 jump-scare 尖啸、全段铺满管弦、用旋律复述画面、结尾完整终止式大和弦。
- **状态**：AI 代定；工具参数（时长上限、BPM、情绪强度、参考音频）按所用音乐工具文档核对。

### 7.4 声画同步表与混音

| 入点 | 出点 | 时长 | 画面 | 声音事件 | ID / 类型 | 备注 |
|---|---|---|---|---|---|---|
| 00:00.0 | 00:05.0 | 5.0s | `SHOT-001` 码头上摇 | 水/风/雨底噪；00:01.0–03.8 船笛；`BGM-001` 低频渐入，2.6s 叠泛音；04.7s 脚步/伞雨前探 | `AMB-001` / `SFX-001` / `BGM-001` | 0.0–3.0s 内完成“雾港氛围 + 钟楼入画”钩子 |
| 00:05.0 | 00:09.0 | 4.0s | `SHOT-002` 沈雾过码头 | 伞面细雨、4 次湿石脚步 05.30/06.05/06.80/07.55，08.15 并步轻擦；衣料/腰包轻响 | `AMB-001` / `SFX-002` | 脚步与落脚帧对齐，容差 ±1–2 帧 |
| 00:09.0 | 00:14.0 | 5.0s | `SHOT-003` 取表·开盖·3:17 | 10.1s 链碰；10.9s 开盖；11.0–12.6 推近；12.6s 卡住齿轮 + 音乐掐断；12.6–13.9 只余伞雨；13.9s 钟声前探 | `SFX-003` / `SFX-004` / `FS-001` / `BGM-001` / `SFX-005` | 12.6s 后无滴答；13.9s 是下一镜声音先入 |
| 00:14.0 | 00:20.0 | 6.0s | `SHOT-004` 雾中钟楼 | 13.9s 钟声起音、长尾至约 18.5s；15.2–18.9s 旁白；17.20–17.55s 百叶轻碰；18.2–19.8s 片名（后期）；18.9s 后音乐轻回，19.5s 渐弱 | `SFX-005` / `FS-002` / `AUD-001` / `SFX-006` / `BGM-001` / `TITLE-001` | 旁白时音乐让位；百叶声落在旁白「钟」后停顿内 |
| **合计** | — | **20.0s** | — | — | — | **时间码一致** |

**混音层级**：旁白最清晰 ＞ 关键音效（开盖、钟声、卡住齿轮）＞ 音乐 ＞ 环境底噪。旁白段 `BGM-001` 与 `AMB-001` 适度让位，钟声余音留在旁白底层但不盖字；12.60–13.90s 刻意“抽空”，让表盘定格只听见伞面细雨；19.5–20.0s 留 0.5s 风雨尾音，不硬切静音。全片对白段落同样以人声优先，不用音乐硬煽情。

---

## 8. ⑤ 剪辑与调色方案

### 8.1 剪辑清单（EDL）与转场

| # | 入点 | 出点 | 时长 | 镜头 | 画面 / 动作摘要 | 转场到下一镜 | 声音 |
|---|---|---|---|---|---|---|---|
| 1 | 00:00.0 | 00:05.0 | 5.0s | `SHOT-001` | 湿石倒影 → 上摇经栈桥、风灯、货轮 → 钟楼入画停稳 | 声音先行 J-cut（04.7s 脚步/伞雨入）+ 05.0s 硬切 | `AMB-001`、`SFX-001`、`BGM-001` |
| 2 | 00:05.0 | 00:09.0 | 4.0s | `SHOT-002` | 沈雾左→右走过码头，风灯暖光扫过，停在灯下，右手伸向左胸袋口 | 动作匹配硬切（右手触袋口 → 下一镜同姿起）+ 09.0s 硬切 | `AMB-001`、`SFX-002` |
| 3 | 00:09.0 | 00:14.0 | 5.0s | `SHOT-003` | 取表、开盖、推近、表盘停在 3:17，雨珠滑过 | 声音先行 J-cut（钟声 13.9s 前探 0.1s）+ 14.0s 硬切 | `SFX-003`、`SFX-004`、`FS-001`、`BGM-001`、`SFX-005` 前探 |
| 4 | 00:14.0 | 00:20.0 | 6.0s | `SHOT-004` | 仰拍钟楼，暖窗亮起 1 秒后被雾吞没；18.2–19.8s 叠片名《雾港钟声》 | 末 0.6s 压暗，20.0s 切黑进正片/下一段 | `SFX-005`、`AUD-001`、`SFX-006`、`BGM-001`；`TITLE-001` 后期 |
| **合计** | — | — | **20.0s** | — | — | — | **与分镜/动画/声音一致** |

- **剪辑节奏**：5.0 / 4.0 / 5.0 / 6.0s；首 3 秒内完成船笛、雾港氛围与钟楼入画；12.6–13.9s 用“表盘定格 + 只余伞雨（13.0–13.8s 雨珠滑落）”制造钟声前的静止；18.4s 雾合吞灯，18.9s 旁白收住后留约 1 秒给片名与收尾。
- **转场规则**：全段只用硬切与声音先行，不用叠化、划像、闪白；唯一“叠”是后期片名 `TITLE-001`，压在雾合后的冷青塔影上，不叠在暖窗峰值上。
- **片名**：`TITLE-001`《雾港钟声》，象牙白宋体/衬线字，字距略放，置于画面中下部（下三分之一上方），18.2–19.8s 叠在 `SHOT-004` 冷青塔影上，19.4s 起画面压暗使片名更清晰，19.8–20.0s 淡出；不遮右上方的钟室暖窗峰值（17.4–18.4s），不与底部旁白字幕重叠；文字绝不交给生成模型。

### 8.2 调色 brief 与 12 章色彩弧线

#### 整体调色

- **整体风格**：低饱和冷青灰悬疑基底 + 煤油暖黄/黄铜金暖点；中高对比，暗部保留层次，灯与黄铜有柔和高光光晕，轻胶片颗粒，轻微暗角；民国海港的湿冷、旧、克制。
- **色板与倾向**：
  - 阴影：深墨青 `#12282D`，略偏蓝青，黑位抬起一点保留雾/栈桥/砖缝细节，**不死黑**。
  - 中间调：冷青灰 `#2E4A4F`，低饱和但不发灰脏；人物墨青短袄要靠轮廓光/明度差从背景分离。
  - 高光：雾灰白 `#C9D2CE`，不冲到纯白；煤油灯与黄铜高光暖黄 `#E0A458` / 金黄 `#B98A3E`，带柔和高光光晕。
  - 表盘：象牙白 `#E8E0CC` 保持中性偏暖，**不被暖光染成土黄**，保证 3:17 与罗马数字清晰。
  - 肤色：自然暖象牙 `#D8B8A0`，冷环境下仍保留血色，不灰绿、不塑料。
  - 暗朱红 `#7C2F2A`：前 20 秒不使用；仅在全片高潮/终局以极小面积（印泥、灯罩、绳结等，具体按定稿）出现，不做大面积红。
- **禁止**：过度青橙、全程同一滤镜、死黑压掉暗部、把黄铜调成荧光黄、把表盘染黄发脏、皮肤灰绿、过度磨皮、重 VHS 噪点、现代数字感高饱和。

#### 逐镜调色（20 秒样段）

| 镜头 | 色彩策略 | 光比与细节 |
|---|---|---|
| `SHOT-001` | 冷青主导约 70%，雾白提亮中远景；风灯与舷灯为小暖点 | 中等对比，暗部留栈桥/水面层次；雾不能灰成一片，钟楼剪影边缘要可辨 |
| `SHOT-002` | 冷青背景 + 右侧风灯暖光扫过人物；墨青短袄保持青绿可辨，与背景分离 | 暖光峰值不过曝，肤色自然；湿地反光有方向；人物轮廓光清楚 |
| `SHOT-003` | 暖光成为主光，集中在右手、表壳与下半张脸；背景稍压暗、风灯虚化成暖色光斑 | 黄铜温润略提饱和，表盘保持干净象牙白；12.6s 后整体饱和度略收 5–8%，让定格更“冷” |
| `SHOT-004` | 冷调回压；钟室暖窗是全画面唯一暖点，17.4–18.4s 短暂提亮后随雾吞没归零 | 塔身暗部保留石墙纹理；暖窗不做探照灯；末 0.6s 压暗为片名留对比 |

#### 12 章色彩、声音与剪辑弧线（AI 代定的制作分段，实际事件以定稿 12 章为准）

| 章节段 | 叙事功能（制作对齐） | 调色 / 光线 | 声音 / 剪辑策略 |
|---|---|---|---|
| CH-001–003 | 雾港起势：码头、怀表、钟楼疑云 | 冷青灰为底，雾白柔亮；码头灯与室内灯为克制暖点；低饱和、中对比 | 环境声留白多；钟声、表盖、脚步清晰；慢切、硬切为主；BGM 稀疏，只在转场与线索点进入 |
| CH-004–006 | 调查推进：线索收紧、人物关系起毛边 | 青灰加深，暖光减少并集中为单光源；阴影更沉；肤色仍暖 | 加入低频脉冲与更密的动作声；`FS-001` 式“缺滴答”可在悬疑点再次短暂出现；剪辑提速，多用动作/视线匹配 |
| CH-007–009 | 逼近真相：合围、危机、钟楼压力上升 | 对比拉高，冷青更硬，煤油暖光更锐；黄铜金色更亮；暗朱红首次极小面积出现 | 雨/风加大；钟声与齿轮声从环境声转为叙事信号；交叉剪辑增加；音乐不煽情，高潮前敢留 0.5–1s 静止 |
| CH-010–012 | 钟楼设局 → 揭穿养父 → 结局 | `LOC-003` 钟室冷青压到最暗，黄铜/煤油暖光只落在钟锤、齿轮、怀表与人物眼睛；揭穿瞬间短促去饱和/抽空，再回收一点暖光；结局是否转晨光/晨雾，按定稿结尾核对 | 回收 `FS-001` 与 `FS-002`：钟声成为设局/揭穿节拍，怀表缺滴答或第一次滴答按定稿机关二选一；复用 12.6s 式“抽空”手法；结尾留 0.8–1.5s 自然尾音 |

### 8.3 字幕、片名与导出

- **旁白字幕**：只保留 `AUD-001` 一条；1–2 行、每行 ≤16–18 字、底部安全区（左右与底部至少留 10% 边距，平台有 UI 时再上调）；象牙白 `#EDE6D6`，细深色描边/底衬，与画面暖灯同色系但不抢眼；不遮表盘与钟室暖窗；显示 15.2–18.9s。
- **SRT 示例**：

```srt
1
00:00:15,200 --> 00:00:18,900
他们都说，那晚的钟，
没响。
```

- **片名**：`TITLE-001` 为后期矢量文字，不生成；位置在画面中下部，旁白字幕在更底部，两者不重叠；片名出现 18.2–19.8s，19.8–20.0s 随画面压暗淡出。
- **导出默认【AI 代定，待平台核对】**：16:9、1920×1080、24fps、20.0s；审片版与母版按交付平台规范选择编码/码率，不写死未核实参数。文件名：`mist-harbor_master_SC-001_v1.mp4`、`mist-harbor_anim_SHOT-003_v1.mp4`、`mist-harbor_bgm_BGM-001_v1.wav` 等。

---

## 9. 制作顺序、回退与质量门

### 9.1 制作顺序

1. **先出锚点图**：`IMG-001` 沈雾、`IMG-002` 养父、`IMG-003` 码头、`IMG-004` 钟楼外景、`IMG-005` 钟室、`IMG-006` 怀表；逐项核对第 2 节锚点。
2. **再出表盘矢量层**：按 `OBJ-001` 规格制作 3:17 表盘（罗马数字、时针过 III、分针 17、秒针 12），替换 `IMG-006` 与 `ANIM-003` 表盘。
3. **2D 动画**：按 `ANIM-001→004` 顺序制作；先锁 `ANIM-002` 结束帧与 `ANIM-003` 起帧的动作匹配，再做 `ANIM-003` 推镜与表盘定格。
4. **配音与声音**：先录 `AUD-001` 实测时长（目标 3.7s，实测超出 4.1s 则压停顿不删字），回填字幕与 `BGM-001` 闪避点；再做环境、音效、音乐与混音。
5. **剪辑、调色、片名与字幕**：按 EDL 在 20.0s 时间线合成；统一调色、加颗粒/高光光晕、叠片名与字幕；输出并质检。
6. **归档**：按 `mist-harbor_<模块>_<ID>_v1.<ext>` 命名，保留每镜首尾帧与提示词版本。

### 9.2 依赖与回退

- **单镜超出工具/制作时长**：`SHOT-003` 在 86f（00:12.6，表盘定格处）拆成“取表开盖 3.6s”+“表盘定格/雨珠 1.4s”两段，尾帧接首帧；`SHOT-004` 在 82f（暖窗亮起）或 106f（暖窗被吞）拆段；`SHOT-002` 按步行循环拆两段，保持同一屏幕方向与落脚相位。
- **角色/场景漂移**：以 `IMG-001`、`IMG-002`、`IMG-003/004/005` 为参考锚点，只重生成变化项；若工具不支持参考图，直接复制完整锚点提示词并人工比对四个不可变锚点。
- **表盘/文字生成错误**：不用生成图直接定稿；一律替换矢量表盘。片名、字幕、铭牌全部后期加字。
- **定稿信息与 AI 代定不一致**：只替换受影响锚点与对应镜头，不重写整套；例如养父姓名变化只改 `IMG-002` 首句和文档称呼，不改空间、镜头与声音结构。

### 9.3 本次专属质量门

- [ ] 4 镜时长 `5.0 + 4.0 + 5.0 + 6.0 = 20.0s`；EDL、动画、声音同步表时间码一致。
- [ ] 沈雾四锚点（右眼尾痣 / 低马尾 + 黄铜齿轮发簪 / 墨青短袄 + 左胸表链 / 深褐工具腰包）在 `IMG-001`、`ANIM-002`、`ANIM-003`、`ANIM-003` 结束帧一致；`ANIM-002` 结束姿态 = `ANIM-003` 起始姿态。
- [ ] 怀表始终在右手，表盖翻向画面左上；3:17 由矢量层保证；`ANIM-003` 12.6s 后秒针全程不动；本段无任何滴答声。
- [ ] 码头/钟楼空间连续：左船、右灯、栈桥左下→右中、远右钟楼；`SHOT-004` 钟楼在右三分线；人物方向左→右；不越轴。
- [ ] 风雨连续：风向海面左→右，雨丝左上→右下；`SHOT-001/002/004` 雨雾方向一致。
- [ ] 钟面始终不可读，不出现 3:17；钟声只一下（13.9s），百叶只轻碰一次（17.2s）；暖窗只亮 17.4–18.4s。
- [ ] 旁白 15.2–18.9s 内音乐让位、字音清楚；18.2–19.8s 片名与底部字幕不重叠、不遮暖窗峰值。
- [ ] 调色保留暗部与肤色暖度，表盘不被染黄；暗朱红不在开场 20 秒内出现。
- [ ] 未生成范围外模块内容；所有未核实工具能力均未写成伪参数。

**可调整入口**：如果定稿里的养父姓名、年龄、左撇子习惯、开场情节或钟楼钟面状态与上述 `AI 代定/待定` 不同，直接指出对应项即可；我只改受影响模块，其余锚点、时长与镜头结构保持不动。
