# 特效与环境动态提示词

用途：视频、2D/3D 动画中的特效设计。好特效不是「满屏粒子」，而是**有起因、有发展阶段、会影响角色与环境、按时衰减**的物理/视觉过程。

## 目录

1. 特效设计的通用语法
2. 十三类特效速查表
3. 特效与角色/环境/光线的交互
4. 2D 与 3D 的特效差异
5. 提示词模板与双语示例
6. 自检清单

## 1. 特效设计的通用语法

每个特效按四段写：

1. **触发（Anticipation/Initiation）**：什么引起？前摇/蓄能/预兆（0.2–0.5s）。
2. **释放（Peak Action）**：形态、方向、速度、规模、颜色、亮度（0.5–2s）。
3. **交互与后果（Interaction）**：照亮/推动/灼烧/遮挡/改变角色与环境；角色/物体如何反应。
4. **衰减/残留（Decay/Residue）**：如何消散、留下什么（烟、灰、水渍、余烬、裂纹、余音）。

**必写参数（用描述词，不编造工具数字参数）**：时间位置与持续、强度变化、方向、尺度（相对人物/场景）、颜色与自发光、与镜头/主体的相对位置、是否循环/单次、是否遮挡主体。需要工具参数时留槽位并注明按工具文档填写。

**特效必须服务叙事**：每个特效回答「它改变了什么」——暴露位置、阻挡去路、揭示能力代价、制造时间压力。纯装饰特效尽量克制。

## 2. 十三类特效速查表

| 特效 | 典型形态 | 阶段写法（起 → 峰 → 尾） | 交互/注意 | 中英关键词 |
|---|---|---|---|---|
| 火焰 | 火舌、火墙、火星 | 引燃点 → 沿路径蔓延 → 体积火墙 → 熄灭余烬/烟 | 自发光照亮周围；热浪扭曲；可燃物焦黑 | `flames, ember particles, volumetric fire, heat distortion, rising smoke` |
| 烟雾 | 薄烟、浓烟、滚滚烟墙 | 源头冒出 → 翻卷上升/扩散 → 被风吹散变薄 | 遮挡视线/人物轮廓；被光源染色；受风向影响 | `wisps of smoke, billowing smoke, drifting haze, backlit by...` |
| 闪电 | 枝状电弧、雷击 | 云层微亮 → 主闪瞬间 → 分叉电流 → 残留余光 | 瞬时光照亮全场；击中处焦痕；角色影子投射 | `forked lightning, brief flash, branching electric arcs, rim-lit silhouettes` |
| 水流 | 雨、水流、水花、浪 | 滴落/流淌 → 冲击/飞溅 → 涟漪/水流 | 打湿衣物、反光、地面水洼；水花受重力下落 | `steady rain, splashing water, concentric ripples, wet reflections` |
| 爆炸 | 火球、冲击波、碎片 | 内缩蓄压 → 火球膨胀+冲击波 → 烟尘碎片下落 | 推倒/掀飞人物、照亮全场景、镜头震动（可选） | `contained blast, expanding fireball, shockwave ring, flying debris, dust cloud` |
| 粒子 | 光点、尘埃、灰烬、花瓣 | 稀疏出现 → 密度/方向变化 → 消散/落地 | 与光/风交互；不要全程遮挡主体 | `floating dust motes in a shaft of light, drifting ash, glowing particles` |
| 魔法阵 | 几何符文、光环 | 线条亮起绘制 → 完整旋转/扩张 → 爆发或熄灭 | 地面/空中位置；照亮角色；绘制顺序可读 | `glowing geometric magic circle, runes igniting, rotating ring, light rising` |
| 能量波 | 冲击波、能量环、气场 | 能量汇聚 → 向外扩散/脉冲 → 衰减 | 推挤空气/碎片/头发衣摆；色温明确 | `pulsing energy wave, expanding shock ring, air distortion, glowing rim` |
| 光束 | 激光、探照、圣光 | 光源点亮 → 直线/锥形射出 → 渐弱/散射 | 空气中的尘/雾显形；照亮路径；遮挡主体需谨慎 | `narrow volumetric light beam, god rays through mist, shimmering dust in the beam` |
| 冰霜 | 结冰、冰晶、寒气 | 霜从接触点蔓延 → 冰晶生长 → 保持/碎裂 | 表面变白、反光；呼吸呵气；行动变慢 | `frost creeping across metal, crystalline ice growth, cold mist, frosted breath` |
| 碎裂 | 玻璃、石块、地面裂纹 | 出现裂纹 → 瞬间崩裂 → 碎片飞散/塌落 | 碎片有重量、轨迹、落点；镜头/角色反应 | `cracks spiderwebbing across glass, shattering into shards, debris falling with weight` |
| 空间扭曲 | 空气涟漪、镜像错位、折叠 | 局部轻微波动 → 扭曲扩大/物体变形 → 恢复或崩塌 | 透视/反射错乱；不要影响角色锚点可读性 | `shimmering air distortion, folding space, warped reflections, rippling reality` |
| 天气效果 | 雨、雪、雾、风、阴云 | 天气状态 + 强度/风向变化 | 全场持续层；角色动作受阻力；光线变暗/散射 | `overcast dawn, drifting mist, slanting rain, wind-blown snow` |

**组合规则**：一场戏 1 个主特效 + 1 个辅助环境动态即可；爆炸+闪电+粒子+烟墙全开会让主体消失。特效颜色进入项目色板（如能量青色、魔法金色），避免每场换色。

## 3. 特效与角色/环境/光线的交互

写特效时至少写一条「后果」：

- **光照**：`雷击瞬间把雨夜巷子照成惨白，人物侧脸高光一闪`；`火墙把两人的影子投在砖墙上`。
- **物理**：`冲击波掀起地面积水，沈砚的围巾向后猛甩`；`冰霜沿门把爬上她的指尖，她缩手`。
- **材质变化**：`雨水让外套变深、头发贴额`；`焦痕留在木门上`；`玻璃碎片在地上反光`。
- **角色反应**：`她被气浪推得后退半步，抬手挡脸`；`他盯着掌心熄灭的符文，呼吸急促`。
- **声音联动**（音效见 `audio-design.md`）：起势前有蓄能/风声，峰值有爆裂/雷鸣，尾部有余响/滴水。

## 4. 2D 与 3D 的特效差异

| 维度 | 2D 动画 | 3D 动画 |
|---|---|---|
| 形态 | 手绘/矢量形状、夸张剪影、有限色阶、线条化粒子 | 体积/粒子模拟、真实光照与材质响应、景深 |
| 帧数 | 特效作画张数、一拍一/一拍二、循环帧；写清循环/单次 | 模拟帧范围、缓存/解算、是否循环 |
| 光照 | 用叠加色层/发光层表现 | 自发光材质、子表面、体积光、反射照亮环境 |
| 写法 | `火焰作画：3 帧蓄势→8 帧爆发→12 帧余烬，主色橙红+亮黄核心` | `Volume fire simulation, 2s, emitting from the left doorway, lighting the wet floor` |
| 风险 | 特效层遮住关键动作 | 模拟吞掉角色/穿模/过曝 |

AI 生成视频/动画的工具能力不确定时，只写视觉结果与时间节拍（工具中立），不写「开启某粒子系统」之类未验证指令。

## 5. 提示词模板与双语示例

**模板**：

```
特效=[名称]；触发=[原因/位置/前摇]；发展=[0–X秒：形态、方向、速度、规模、颜色]；
交互=[照亮/推动/遮挡/材质变化/角色反应]；衰减=[残留物/消散时间]；镜头=[特写/慢动作/固定]；
禁止=[遮挡主体/颜色漂移/全程满屏/无来源]
```

**示例：雨夜巷战——能量波震碎积水（3 秒，与镜头锁定）**

中文：
`3秒镜头。触发：女黑客左腕终端青色光环骤然收紧（0–0.4秒），她单膝落地，手掌按向积水路面。发展：0.4–1.2秒，一圈青色能量波从掌心向外扩张，卷起地面积水形成半透明水墙，水珠在空中短暂悬停；1.2–1.8秒能量波撞上两侧霓虹招牌，水墙炸成细密水雾，招牌灯光闪烁。交互：青光照亮她的侧脸和湿透的雨衣，气浪把接头人推得后退两步、西装下摆翻飞；水雾在霓虹中形成短暂彩虹折射。衰减：1.8–3秒，水雾缓缓落下，积水恢复反光，只剩终端微光渐暗。镜头：低机位，从手掌特写快速后拉至全景，落地瞬间轻微震动。保持角色服装与左腕终端一致；不要出现文字、火焰或彩色烟雾遮蔽主体。`

English:
`3-second shot. Trigger: the cyan ring on the hacker's left wrist terminal suddenly contracts (0–0.4s); she drops to one knee and presses her palm to the flooded pavement. Development: 0.4–1.2s, a ring of cyan energy expands outward from her palm, lifting the surface water into a translucent wall with droplets suspended mid-air; 1.2–1.8s, the wave hits the neon signs on both sides, the water wall bursts into fine mist, and the signs flicker. Interaction: cyan light rakes across her profile and soaked rain jacket; the shock pushes the contact man back two steps, his suit jacket flapping; mist briefly refracts a rainbow in the neon. Decay: 1.8–3s, the mist drifts down, puddles settle back into reflections, and the terminal glow fades. Camera: low angle, whip pull-back from palm close-up to wide shot, slight camera shake on impact. Keep character and wrist terminal consistent; no text, no fire, no colored smoke obscuring the subject.`

## 6. 自检清单

- [ ] 特效有触发—发展—衰减，时间位置/持续/强度明确。
- [ ] 有至少一条对角色、环境、光线或材质的交互后果。
- [ ] 颜色与项目色板一致；强度不遮蔽主体和关键动作。
- [ ] 2D 写法含帧/层/循环信息；3D 写法含模拟范围/光照/碰撞，按所选模态。
- [ ] 中英提示词描述同一特效过程；没有编造工具参数。
- [ ] 用户只要特效提示词时，不附整份分镜、人物小传等未选内容。
