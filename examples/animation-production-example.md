# 示例三｜3D 动画制作：15 秒短片《追灯》全流程

> 本示例演示：用户只有动画想法、不写小说/人物小传 → 固定最小视觉锚点 → 15 秒 3D 分镜（时长精确合计）→ 中英提示词 → 声音与后期建议。交付范围仅限用户点名的模块。

## 场景｜用户请求

**用户：** 我有个 3D 动画短片想法，不用写小说，也不要人物小传和世界观。做成 15 秒制作方案：雪夜旧石桥上，一个穿红斗篷的小女孩追一盏会飞的纸灯，纸灯引她躲过桥面塌陷。给我分镜、3D 动画提示词（中英）、声音设计和后期建议。

**AI：**

本次交付清单：15 秒分镜 + 4 个镜头的 3D 动画提示词（中英，可复制）+ 声音设计 + 后期建议。未选模块（小说、人物小传、世界观、图片提示词集）不生成。

**最小锚点（从你的描述固定，未指定处标假设）**
- `CHAR-001 阿萤`：约 8 岁女孩，红色短斗篷 + 红棉袄、双丸子头、红围巾、深色棉裤、旧布棉鞋；动作轻快但重心稳。
- `OBJ-001 纸灯`：巴掌大的暖金色半透明纸灯，鱼形骨架，尾端系一条细红飘带；会自己飞，光随情绪明暗。
- `LOC-001 雪夜旧石桥`：青灰条石拱桥，桥面积雪，两侧矮石栏，桥下黑色河水；远处两岸人家灯火。
- `STYLE`：高精度风格化 3D 动画（手绘感 PBR），午夜蓝雪夜 × 暖金纸灯 × 朱红斗篷；24fps、16:9 为**当前假设**（按目标工具/平台调整）；工具中立提示词，具体时长档位/参考图能力待按目标工具核对。

## 1. 分镜表｜总时长 15.0s

| 镜头 | 时长 | 景别/角度 | 画面与动作 | 运镜 | 光线/色调 | 声音 | 衔接 |
|---|---|---|---|---|---|---|---|
| SHOT-001 | 3.0s | 大远景→全景，低机位 | 雪夜石桥横跨黑河；阿萤在桥右侧（画右）抬头，纸灯从她头顶飘向前方。动作：阿萤仰头、迈半步；纸灯上下轻晃，红飘带被风吹向右侧（桥中）。 | 从桥下河面缓慢上摇到桥面，再轻推向纸灯；速度先慢后微快 | 午夜蓝雪景，远处窗灯暖点；纸灯暖金在画右上 | 风雪底噪、河水流声、纸灯轻响；音乐盒单音进入 | 动作/视线匹配：阿萤看向灯 → SHOT-002 追灯 |
| SHOT-002 | 3.5s | 中景，侧面平视 | 阿萤从左入画向右追灯，红斗篷和围巾向后飘；布鞋踩雪溅起雪粒；纸灯在前方约两步远忽高忽低，像在等她。 | 侧向跟移，与阿萤同速向右；保持纸灯在前景 | 雪地被灯笼映出暖金光带；呼吸白雾 | 踩雪声（节奏渐快）、布料摩擦、纸灯扑动；音乐盒旋律展开 | 方向连续：向右跑出画 → SHOT-003 画右入画 |
| SHOT-003 | 5.0s | 全景→略俯中景，手持感 | 纸灯突然向桥中央俯冲，红飘带扫过桥面；阿萤追到桥中，石板在她前脚下裂开下陷，雪与碎石坠向黑河；她急停后仰，右手抓空，左手撑地，红围巾甩到面前；纸灯回旋，红飘带扫过她指尖，引向右侧安全桥面；她蹬地向右跃起。 | 先跟灯快速下压，桥裂时轻微震动，随后向右快速摇跟阿萤起跳，落点前停稳 | 纸灯骤亮，暖光扫过裂缝；桥下冷黑，雪尘在暖光里飞 | 石板脆裂→低沉重响、冰块/石屑落水、急停雪声、衣料猛甩；音乐骤停半拍 | 动作匹配：跃出画面右侧 → SHOT-004 落在雪岸 |
| SHOT-004 | 3.5s | 中景，略低机位 | 阿萤落在右侧桥头雪岸，前滚一圈半跪稳住，红斗篷沾雪；身后桥中段轰然塌入河中，雪雾扬起；纸灯缓缓落在她摊开的掌心，光转柔，照亮她的脸；她抬头望向对岸，微微一笑，红飘带轻轻搭在她手腕上。 | 从落点侧面中景轻推至近景；末 1s 停稳定格 | 纸灯暖金成为主光；背景塌桥与雪雾在冷蓝中；朱红/暖金/午夜蓝三色收束 | 落地闷响与雪声、远桥塌落、纸灯落掌「叮」一声轻响；音乐在落掌处回暖，留 1s 风雪尾音 | 收束定格（如做系列，可留红飘带指向画外作为下一集钩子） |

**时长核对：3.0 + 3.5 + 5.0 + 3.5 = 15.0s，与目标一致。**

**连续性锁定**：CHAR-001 始终为红短斗篷 + 红棉袄 + 双丸子头 + 红围巾 + 深色棉裤 + 旧布棉鞋；OBJ-001 始终为暖金半透明鱼形纸灯 + 细红飘带；LOC-001 桥面在 SHOT-003 前完整，SHOT-003 从中段起裂，SHOT-004 中段已塌；阿萤运动方向始终由左→右；屏幕轴线保持在桥南侧；纸灯在 SHOT-003 末尾到 SHOT-004 落到掌心，位置连续。

## 2. 镜头详细卡与中英提示词

> 通用锁点（四个镜头都适用）：`CHAR-001 阿萤：红短斗篷、红棉袄、双丸子头、红围巾、深色棉裤、旧布棉鞋｜OBJ-001：暖金半透明鱼形纸灯、细红飘带、微光｜LOC-001：雪夜青灰条石拱桥、矮石栏、桥下黑河、远处人家灯火｜屏幕方向：左→右｜风格：高精度风格化 3D 动画，手绘感 PBR，体积雪，电影感浅景深，午夜蓝 + 朱红 + 暖金。`

### SHOT-001｜3.0s｜建立 + 钩子

- **动作**：起始：阿萤在桥右侧仰头站立，纸灯悬在她头顶偏右；过程：纸灯轻晃着向前飘出两步，红飘带被风吹向桥中；阿萤仰头、右脚迈出半步，伸手没够到；结束：她视线锁定前方纸灯，重心前移。
- **镜头**：低机位大远景起，从河面缓慢上摇到桥面全景，再略推近纸灯；速度前慢后微快。
- **环境/光**：持续细密斜雪，河面薄雾，远处窗灯暖点；纸灯暖金为画面最亮点；冷蓝雪夜对比。
- **中文提示词**：`3秒，高精度风格化3D动画，24fps，16:9，雪夜旧青石拱桥。起始：低机位贴近黑色河面，桥身横跨画面，桥面积雪；穿红斗篷、红棉袄、扎双丸子头、系红围巾的8岁女孩阿萤站在桥右侧，仰头看着头顶一盏暖金色半透明鱼形纸灯，灯尾细红飘带随风飘动。动作：镜头从河面缓慢上摇至桥面全景并轻推向纸灯；纸灯轻晃着向前飘出，红飘带被风吹向桥中，阿萤仰头、右脚迈出半步伸手去够。环境：细密斜雪、河面薄雾、远岸人家暖色窗灯，青灰石栏和拱洞可辨。光线：午夜蓝雪景为主，纸灯暖金光晕是画面最亮点。结束：阿萤视线锁定前方纸灯，重心前移；镜头略偏向桥中。风格：手绘感PBR材质、体积雪、电影感浅景深、细腻雪粒与纸灯透光；无文字水印。`
- **English prompt**：`3-second high-end stylized 3D animation, 24fps, 16:9, an old bluestone arch bridge on a snowy night. Start low over the black river, the bridge spanning the frame under fresh snow; A-Ying, an 8-year-old girl in a short red cloak, red padded jacket, twin hair buns and red scarf, stands on the right side of the bridge looking up at a palm-sized warm-gold translucent paper lantern shaped like a fish, its thin red ribbon fluttering in the wind. Action: the camera slowly tilts up from the river to a wide bridge view and eases toward the lantern; the lantern bobs forward, its ribbon pulling toward mid-bridge, while A-Ying tilts her head, takes half a step and reaches for it. Environment: fine slanting snow, mist over the river, warm distant house lights, grey stone railings and arch clearly readable. Lighting: midnight-blue snow night with the lantern's warm gold glow as the brightest point. End: her eyes lock on the lantern ahead, weight shifting forward. Painterly PBR textures, volumetric snow, cinematic shallow depth of field, delicate snow grains and glowing paper translucency; no text or watermark.`

### SHOT-002｜3.5s｜追逐

- **动作**：起始：阿萤从画左入画，右腿前迈、左臂后摆；过程：向右小跑追灯，双脚交替踩雪溅起雪粒，红斗篷下摆与围巾向后飘；纸灯在前方两步远忽高忽低；结束：她跑至画右边缘，视线与手仍朝向右前方的灯。
- **镜头**：侧向跟移中景，与阿萤同速向右，纸灯保持在画面右上前景；固定高度，轻微跟随起伏。
- **中文提示词**：`3.5秒，中景侧面平视，侧向跟移镜头与女孩同速向右移动。阿萤（红短斗篷、红棉袄、双丸子头、红围巾、深色棉裤、旧布棉鞋）从画左入画，在积雪的石桥上向右小跑，步频轻快，布鞋踩雪溅起细碎雪粒，红斗篷下摆和围巾向后飘，口中呼出白雾；暖金色鱼形纸灯在她前方约两步远、画面右上前景中忽高忽低地飘，尾端红飘带轻摆。镜头保持阿萤中景与纸灯同框，右侧留出前进空间。环境：斜雪、矮石栏、桥下黑河与远处暖窗灯。光线：雪地冷蓝，纸灯暖金光带扫过她身前；手绘感PBR，体积雪，电影浅景深。结束：阿萤与纸灯接近画面右侧，方向保持左→右。`
- **English prompt**：`3.5-second side-view medium shot, tracking right at the same speed as the girl. A-Ying (short red cloak, red padded jacket, twin buns, red scarf, dark padded trousers, worn cloth boots) enters from frame left and jogs right across the snow-covered stone bridge; her boots kick up fine snow, the cloak hem and scarf stream behind her, and her breath fogs in the cold. The warm-gold fish-shaped paper lantern floats two steps ahead in the upper-right foreground, bobbing up and down, its red ribbon trailing. Keep both girl and lantern in frame, with space to the right for her movement. Slanting snow, low stone railing, black river below, warm distant windows. Cool blue snow light, the lantern's warm glow sweeping across her front; painterly PBR, volumetric snow, cinematic shallow depth of field. End near frame right, direction left to right.`

### SHOT-003｜5.0s｜转折/危机（核心镜头）

- **动作**：起始（0–1.0s）：纸灯突然加速向桥中央俯冲，红飘带扫过桥面；阿萤追到桥中，右脚刚踏上一块石板。发展（1.0–2.2s）：脚下石板出现裂纹并下陷，裂缝向她脚边蔓延，积雪和碎石坠向黑河；她急停、身体后仰、双臂张开，右手抓空，左手向下撑住身后石板，红围巾被甩到面前。转折（2.2–3.4s）：纸灯在她前方急转回旋，红飘带扫过她伸出的指尖，灯身向右侧安全桥面偏转，暖光扫过她脸部。解决（3.4–5.0s）：阿萤重心压向右脚，蹬地向右前方跃出，红斗篷和围巾被气流拉向身后，右手向前伸够纸灯飘带；镜头向右跟移，她跃出画面右侧。
- **镜头**：全景起；0–1.5s 低机位快速跟灯向桥中下压；1.5–2.2s 轻微震动急停；2.2–3.4s 回正并略俯；3.4–5.0s 向右快速摇跟阿萤起跳，末帧稳定在右侧安全桥面。
- **物理**：石板先出现裂纹再碎裂下坠；碎块受重力落向河面；阿萤急停时脚下雪被推起，后仰时重心落在后脚，左手撑地受力；衣物延迟 2–3 帧。
- **中文提示词**：`5秒，高精度风格化3D动画。起始：雪夜石桥中段，暖金色鱼形纸灯突然加速向下俯冲，细红飘带贴着桥面扫过；红斗篷女孩阿萤从画左追到桥中，右脚刚踏上石板。发展：石板在她脚下裂开、下陷，裂纹向四周蔓延，积雪与碎石坠向桥下黑河；阿萤急停后仰，双臂张开，右手抓空，左手向下撑住身后石板，红围巾甩到脸前，呼吸成白雾。转折：纸灯在她面前急转回旋，红飘带扫过她伸出的指尖，灯身偏向右侧安全桥面，暖光扫过她的脸；她重心压向右脚，蹬地向右前方跃出，红斗篷与围巾被气流拉向身后，右手前伸够向红飘带。镜头：全景起，先低机位跟灯下压，桥裂时轻微震动，随后向右快速摇跟女孩起跳并停稳在右侧安全桥面。环境：斜雪、桥下黑河、远处暖窗灯；纸灯暖光扫过裂缝与飞雪。保持阿萤服装、纸灯形态、屏幕方向左→右一致；石块有重量地下坠，衣物有滞后，无穿模。`
- **English prompt**：`5-second high-end stylized 3D animation. Start: mid-bridge on the snowy stone bridge, the warm-gold fish-shaped paper lantern suddenly dives toward the deck, its thin red ribbon sweeping low across the stones; A-Ying in her red cloak runs in from frame left and plants her right foot on a slab. Development: the slab cracks and gives way under her, fissures spreading outward as snow and stone chunks tumble toward the black river; she skids to a halt, leans back, arms flung wide, right hand grasping air, left hand bracing on the slab behind her, her red scarf whipping across her face and her breath turning to white mist. Turn: the lantern whips back in a tight arc, its red ribbon brushing her outstretched fingertips and angling toward the safe right side of the bridge, warm light sweeping across her face; she loads her weight onto her right foot and leaps up and right, red cloak and scarf dragged behind, right hand reaching for the ribbon. Camera: wide shot, low angle diving with the lantern, a slight shake as the bridge cracks, then a fast pan right following her leap and settling on the safe side. Slanting snow, black river below, warm distant windows; lantern glow rakes across cracks and flying snow. Keep her outfit, lantern design, and left-to-right screen direction consistent; debris falls with weight, cloth lags, no clipping.`

### SHOT-004｜3.5s｜落点/余韵

- **动作**：起始（0–0.8s）：阿萤落在右侧桥头雪岸，前脚掌着地后屈膝前滚半圈，红斗篷翻起又落下，雪粒溅开。发展（0.8–1.8s）：她单膝跪稳、喘气，抬头；身后桥中段轰然塌入黑河，雪雾与木石碎片扬起；纸灯从右上方缓缓飘落，停在她摊开的掌心，灯身微亮，暖光转柔，红飘带搭在她手腕上。结束（1.8–3.5s）：她低头看灯，再抬眼望向对岸，露出一个很轻的笑；镜头轻推到近景，末 1 秒停稳。
- **镜头**：落点侧面中景起，随落地轻微震动，纸灯落掌时轻推至近景，末段停稳。
- **中文提示词**：`3.5秒，中景起，侧面略低机位。红斗篷女孩阿萤落在右侧桥头积雪的河岸上，前脚掌着地、屈膝前滚半圈，红斗篷翻起又落下，雪粒溅开；她单膝跪稳，喘息，抬头。身后桥中段轰然塌入黑色河水，雪雾和木石碎片扬起；暖金色鱼形纸灯从右上方缓缓飘落，停在她摊开的掌心，灯身微亮、暖光转柔，红飘带轻轻搭在她手腕上。她低头看灯，又抬眼望向对岸，露出很轻的笑。镜头从落点侧面中景轻推至近景，末1秒停稳。环境：雪雾、冷蓝夜色、远处暖窗灯；纸灯暖金成为主光，照亮她的脸和红围巾；手绘感PBR，体积雪，浅景深，无文字水印。保持阿萤服装与纸灯形态一致。`
- **English prompt**：`3.5-second shot starting as a side medium shot from a slightly low angle. A-Ying in the red cloak lands on the snowy right bank, absorbs the landing on the balls of her feet, tucks into half a forward roll, her cloak flipping up and flopping down, snow spraying; she comes up on one knee, panting, and lifts her head. Behind her, the mid-section of the bridge collapses into the black river, throwing up snow mist, wood and stone. The warm-gold fish-shaped paper lantern drifts down from the upper right and settles into her open palm; its glow softens, the red ribbon curling over her wrist. She looks down at the lantern, then up across the river, and gives a small, quiet smile. Camera eases from a side medium shot into a close-up, then holds for the last second. Environment: snow mist, cold blue night, warm distant windows; the lantern becomes the key light on her face and red scarf; painterly PBR, volumetric snow, shallow depth of field, no text or watermark. Keep her outfit and the lantern design consistent.`

**中文负面词（通用）**：`换装，红斗篷变色或消失，双丸子头变发型，纸灯变普通灯笼/变形/熄灭，飘带断掉，多余手指，肢体扭曲，脚滑步，脚穿桥面，石板悬空不下坠，纸灯突然变大，雪粒静止，桥提前塌/塌了又复原，人物方向反向，镜头越轴，文字水印，低清塑料质感，过曝，风格漂移。`
**English negative**：`outfit change, red cloak missing or recolored, hairstyle change, lantern turning into a generic lantern or vanishing, missing ribbon, extra fingers, warped limbs, foot sliding, feet clipping through stone, floating debris, lantern suddenly changing size, frozen snow, bridge collapsing early or un-collapsing, reversed screen direction, broken axis, text, watermark, low-res plastic look, overexposure, style drift.`

## 3. 声音设计｜AUD/SFX/BGM

| ID | 类型 | 触发画面/时间 | 内容 | 备注 |
|---|---|---|---|---|
| AMB-001 | 环境声 | 全片 0–15s | 风雪低鸣、远处河水、偶尔木桥轻响 | 持续；对白无，无需让位 |
| SFX-001 | 动作声 | SHOT-002 0–3.5s | 布鞋踩雪「咯吱」节奏随小跑加快、斗篷布料摩擦、纸灯纸面扑动 | 与步频对齐 |
| SFX-002 | 动作/场景 | SHOT-003 1.0–1.6s | 石板裂纹「咔啦」→ 脆裂、碎块落水闷响 | 桥裂前 0.2s 环境声短暂抽空 |
| SFX-003 | 动作声 | SHOT-003 3.4–5.0s | 急停推雪、蹬地、布料猛甩 | 随跳跃起势 |
| SFX-004 | 动作/场景 | SHOT-004 0.7–2.0s | 落地闷响、雪地滚动、远处桥塌低频轰响 | 不压过纸灯落掌的轻响 |
| SFX-005 | 道具声 | SHOT-004 1.8s | 纸灯落掌「叮」一声轻响 + 纸面轻颤 | 与灯光亮起同帧 |
| BGM-001 | 音乐 | 0–15s | 八音盒 + 弦乐/长笛：0–3s 单音悬疑→3–11s 轻快追逐、旋律展开→桥裂处骤停半拍→11–15s 落掌回暖，末 1s 只留风雪 | 不出现人声歌词；15s 版，另可做 30s 循环版 |

**关键同步点**：SHOT-003 桥裂瞬间（约总时间 7.5s）音乐骤停留 0.5s，只余石板与风雪；SHOT-004 纸灯落掌（约总时间 13.3s）「叮」+ 音乐回暖；结尾 1s 风雪自然收尾。

## 4. 后期建议｜调色 · 字幕 · 输出

- **调色**：整体午夜蓝雪景（冷、低饱和但保留雪层次），阿萤朱红斗篷与围巾为第一视觉锚点，纸灯暖金为第二锚点与主光源；SHOT-003 裂缝/雪尘被暖光照亮，避免暗部死黑吞掉石桥结构；SHOT-004 暖光柔和上升、雪雾偏蓝，结尾对比降低留余韵。
- **转场**：SHOT-001→002 视线/动作匹配硬切；002→003 方向连续硬切；003→004 动作匹配硬切（跃出画面右→落在右侧雪岸）；不加叠化或花哨特效，保护动作节奏。
- **字幕/文字**：本片无对白；如平台需要标题/片名，后期在开头 0.8–1.2s 以简洁字体叠加《追灯》，不交给生成模型写画面文字；不遮挡纸灯与女孩。
- **输出清单**：15.0s 成片（16:9/24fps 为当前假设，按平台调整）、本分镜与提示词文档、声音同步表。未选发布文案/封面，不生成。
- **工具适配说明**：以上为中英双语工具中立提示词；不同视频生成工具对单次时长（可能不足 5s）、多镜头输入、参考图/首尾帧的支持不同，**未核实的能力不假设**。若单次时长受限：按 SHOT 拆开逐镜生成，上一镜结束帧作为下一镜起始参考；SHOT-003 可拆为「3.0s 桥裂急停 + 2.0s 回旋引路起跳」，总时长仍 5.0s，动作方向与纸灯位置必须连续。

## 示例要点

1. **独立制作请求不强迫先写故事**：直接固定最小锚点（CHAR/OBJ/LOC/风格），不输出人物小传或世界观。
2. **时长精确**：3.0+3.5+5.0+3.5=15.0s；每镜有起止动作、景别运镜、光线、连续性锁点与衔接。
3. **提示词不是小说翻译**：每条有秒级动作节拍、重心/物理、镜头起止、纸灯位置与红飘带、屏幕方向，可直接执行。
4. **跨模块一致**：分镜 → 3D 提示词 → 声音同步表 → 调色/转场共享同一组 ID、时间点与视觉锚点。
5. **输出不越界**：用户没要小说/人物小传/图片提示词集/发布文案，回应中没有这些模块；工具能力未核实处明确标注假设与待核对。
