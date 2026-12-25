# 故事连续性与档案管理

用途：长篇、系列、跨会话项目，以及任何中途修改。连续性不是「记住很多设定」，而是有一套**单一事实源、明确状态、变更追踪、恢复协议**。

## 目录

1. 项目目录与档案职责
2. 状态模型与事实优先级
3. `project.json` 结构
4. 修改影响检查协议
5. 章节创作与回执更新
6. 跨会话恢复协议
7. 导出、导入与迁移
8. 脚本使用与人工兜底

## 1. 项目目录与档案职责

默认工作目录：`story-projects/<slug>/`（用户指定路径时从其指定）。模板在 `templates/`，档案实例在项目目录。

```
story-projects/<slug>/
├── project.json            # 结构化事实索引（脚本可校验）
├── story-profile.md        # Story Profile：基本信息、规格、核心、状态摘要
├── character-bible.md      # Character Bible：全部人物卡（CHAR-###）
├── world-bible.md          # World Bible：规则、时代、势力、科技/能力体系
├── relationship-map.md     # Relationship Map：关系与张力、隐藏关系
├── location-bible.md       # Location Bible：地点与空间（LOC-###）
├── object-bible.md         # Object Bible：道具与流转（OBJ-###）
├── plot-bible.md           # Plot Bible：主线、支线、转折、高潮、结局
├── foreshadowing.md        # Foreshadowing：FS-### 伏笔账本
├── timeline.md             # Timeline：故事时间线 + 叙事顺序
├── chapter-log.md          # Chapter Log：逐章回执与状态变化
├── chapters/               # 正文：CH-001.md ...
└── outputs/                # 仅保存用户选定的交付物
```

- **单一事实源**：结构化事实以 `project.json` 为准；叙述与细节以各 Markdown 档案为准；正文以 `chapters/` 为准。三处冲突时按第 2 节优先级处理并立即修正。
- 只建立项目实际需要的档案；短篇/一次性请求不必建全套目录，但长篇/系列/跨会话必须建。

## 2. 状态模型与事实优先级

### 2.1 设定状态

| 标签 | 代码 | 进入条件 | 下游使用规则 |
|---|---|---|---|
| `已确认` | `CONFIRMED` | 用户明确选择/接受/直接给出 | 硬约束；修改需影响检查 |
| `AI 推荐` | `AI_SUGGESTED` | AI 建议但用户未表态 | 不得作为定论；下游使用前需确认或降级为暂定 |
| `AI 代定` | `AI_DECIDED` | 用户授权 AI 决定，或跳过时 AI 补位 | 可作为定论使用，但必须允许用户修改 |
| `暂定` | `PROVISIONAL` | 为继续创作临时采用 | 下游依赖需标明；重大揭示/结局前复核 |
| `待定` | `OPEN` | 尚未决定 | 不得写死；下游用可逆占位 |
| `已修改` | `SUPERSEDED` | 被新值替代的旧值 | 仅保留历史与影响记录，不再约束下游 |

**辅助枚举**：章节状态 `PLANNED / DRAFT / DONE / REVISED`；伏笔生命周期 `PLANNED / PLANTED / REINFORCED / PAID_OFF / ABANDONED`。

### 2.2 事实优先级（冲突时从高到低）

1. 用户当前消息中的明确指示（最新优先）。
2. 档案中 `已确认` 的事实。
3. 档案中 `AI 代定` 的事实。
4. `暂定` 事实（仅在没有更高优先级时使用）。
5. `AI 推荐`（只是提案，不进入正文作为事实）。
6. 模型记忆/推断（最低；与 1–5 冲突时丢弃）。

用户最新指示改变已确认事实时，不争论「档案里不是这样」，而是更新设定、执行影响检查并告知后果。

## 3. `project.json` 结构

脚本 `scripts/story_project.py init` 生成骨架；手工维护时遵循同样字段。

```json
{
  "schema_version": 1,
  "title": "回声证词",
  "slug": "echo-testimony",
  "language": "zh-CN",
  "created_at": "2026-12-26T00:00:00+00:00",
  "updated_at": "2026-12-26T00:00:00+00:00",
  "stage": {"current": 1, "name": "灵感与故事主题", "completed": []},
  "spec": {
    "status": "OPEN",
    "total_words": 10000,
    "chapters": 10,
    "chapter_words": 1000,
    "length_tier": "短篇",
    "pov": "first",
    "structure": "mystery",
    "audience": "adult",
    "pacing": "balanced",
    "style": []
  },
  "settings": [
    {"id": "SET-001", "key": "核心规则", "value": "记忆可作证但会损失情感", "status": "CONFIRMED", "note": ""}
  ],
  "characters": [
    {"id": "CHAR-001", "name": "沈砚", "role": "protagonist", "status": "CONFIRMED", "identity": "记忆修复师", "goal": "", "motivation": "", "weakness": "", "secret": "", "visual_anchor": "左眉有疤", "first_chapter": 1}
  ],
  "world": {
    "rules": [{"id": "RULE-001", "name": "记忆提取", "rule": "", "cost": "", "limit": "", "status": "CONFIRMED"}],
    "factions": [],
    "locations": [{"id": "LOC-001", "name": "雾港钟楼", "status": "CONFIRMED", "summary": "", "visual_anchor": ""}],
    "objects": [{"id": "OBJ-001", "name": "停在 3:17 的怀表", "status": "CONFIRMED", "function": "", "current_holder": "沈砚", "visual_anchor": "黄铜表壳、停在 3:17"}]
  },
  "relationships": [
    {"from": "CHAR-001", "to": "CHAR-002", "surface": "养父子", "tension": "依赖与控制", "hidden": "养父知道怀表秘密", "status": "CONFIRMED"}
  ],
  "plot": {"status": "OPEN", "premise": "", "goal": "", "conflict": "", "turning_point": "", "climax": "", "resolution": "", "theme": ""},
  "foreshadowing": [
    {"id": "FS-001", "label": "怀表停在 3:17", "purpose": "结局反转", "planted_chapter": 2, "reinforced_chapters": [5], "payoff_chapter": 9, "status": "PLANTED", "clues": ["停表时间", "养父左撇子"]}
  ],
  "chapters": [
    {"id": "CH-001", "number": 1, "title": "雨夜取件", "status": "PLANNED", "target_words": 1000, "actual_words": null, "pov": "first", "summary": "", "character_ids": ["CHAR-001"], "location_ids": ["LOC-001"], "object_ids": ["OBJ-001"], "foreshadowing_ids": ["FS-001"], "ending_hook": "", "record": "", "file": "chapters/CH-001.md"}
  ],
  "timeline": [
    {"id": "TL-001", "chapter": "CH-001", "story_time": "雨夜 21:10", "event": "沈砚收到匿名取件短信", "status": "CONFIRMED"}
  ],
  "output_selection": {"selected": [], "mode": "", "depth": "", "language": ""},
  "handoff": {"next_action": "确认规格", "last_user_request": "", "notes": ""},
  "history": [
    {"id": "CHG-001", "at": "2026-12-26T00:00:00+00:00", "change": "将主角身份由孤儿改为皇室继承人", "from": "孤儿", "to": "皇室继承人", "status": "CONFIRMED", "affected": ["CHAR-001", "CH-001", "FS-001"]}
  ]
}
```

**ID 规则**：`CHAR-###` 人物、`LOC-###` 地点、`OBJ-###` 道具、`FS-###` 伏笔、`CH-###` 章节、`RULE-###` 世界规则、`SET-###` 设定条目、`TL-###` 时间线事件、`CHG-###` 变更记录、`SC-###` 场次、`SHOT-###` 镜头。编号三位递增，不复用已删除编号。

**机器校验规则（`validate`）**：必填字段齐全；状态值合法；ID 唯一且格式正确；所有交叉引用存在；章节编号不重复且不超规格；已完结章节必须有实际字数且在目标字数 70%–130% 内；已规划章节目标字数合计不得超过总字数 110%；规格三值明显不匹配时给警告。

## 4. 修改影响检查协议

触发：用户要求修改任何 `已确认` 或已写入正文的事实（身份、关系、世界规则、能力限制、关键道具、结局等）。

**步骤：**

1. **冻结下游**：暂停写正文、做分镜/提示词等依赖该设定的工作。
2. **定义变更**：`旧值 [已修改] → 新值 [状态]`，记录用户原话与授权边界（只改设定？连正文一起重写？）。
3. **扫描七层依赖**：
   - L1 人物过去/动机/秘密；L2 人物关系与立场；L3 世界观规则/制度/势力；L4 核心冲突/反派逻辑/赌注；L5 大纲与章节计划；L6 伏笔埋设/回收与结局；L7 已写正文、时间线、视觉/动画/声音资产。
4. **产出影响表**（展示给用户）：

```markdown
## 修改确认
- 旧值 [已修改]：普通快递员、孤儿
- 新值 [已确认]：帝国皇室流落在外的继承人（公开身份仍为孤儿）
- 变更编号：CHG-004

## 影响表
| 对象 | 现有内容 | 影响 | 建议处理 | 状态变化 |
|---|---|---|---|---|
| CH-001 送药动机 | 为生存冒险 | 若为隐藏身份/被安排，动机削弱 | 改为「不知情的自保 + 怀表线索」 | CH-001 待修 |
| 第 2 章台词「没根的人」 | 所长的羞辱 | 变成反讽，需补所长是否知情的线索 | 保留台词，加所长视线落在怀表上 | 待授权 |
| ... | ... | ... | ... | ... |

## 需你决定
1. 被改身份何时对读者揭示？
2. 已写的第 1–3 章：只生成回改清单，还是直接重写？

我不会自动重写已写章节正文；你确认后我再改并同步档案。
```

5. **应用授权部分**：更新 `project.json` 的相关字段（旧值写入 `history`，新值按授权标 `已确认` 或 `待定`），同步全部 Markdown 档案、伏笔表、时间线；受影响章节状态改为 `REVISED` 或标 `需回改`。
6. **验证**：运行/模拟校验；检查人物动机、时间线、伏笔、章节字数与规格；输出变更摘要（`CHG-###`）。
7. **未授权项**保持原样并在影响表标 `待授权`，不得悄悄改掉，也不得在后续正文中当作已改。

**重要区分**：用户说「把林默改成皇室继承人」= 授权修改人物设定；不等于授权重写已发布章节、删除旧角色或自动改变结局。默认更新设定 + 给回改清单，重写正文需额外确认（除非用户明确说「连正文一起改」）。

## 5. 章节创作与回执更新

### 5.1 写前检查（从档案提取，不凭印象）

- 本章 `CH-###` 目标字数、POV、时间锚点、地点、出场人物及当前状态/外观锚点；
- 本章推进/回收的 `FS-###`；哪些 `待定` 信息不能提前揭晓；
- 上一章结尾状态/钩子；世界规则相关限制；用户对本章的特别要求；
- 输出模式：本次只给正文，还是正文+回执。

### 5.2 写后回执（`templates/chapter-record.md`）

```markdown
### CH-004 回执
- 状态：已写（DONE）｜字数：目标 1000 / 实际 1032
- 新增/变更事实：沈砚的修复仪曾被他人使用【待定】；监督处存在「静音程序」【暂定】
- 人物状态：沈砚—左手轻伤；保持怕水；左眉疤未变
- 伏笔：FS-002 蓝色药瓶（推进）；FS-005 母亲的歌（新埋，CH-004）
- 时间线：紧接 CH-003 当晚，02:10–03:00
- 结尾状态/下一章钩子：门外有人递水，沈砚没有开门 → CH-005 承接
```

- 回执默认 ≤6 行（用户只要正文时可缩成 3 行）；用户明确不要任何附加时，不展示，但把同样内容写入 `chapter-log.md` 与 `project.json`。
- **新引入的细节**：若可能影响后续（地点、组织、能力、道具、人物关系），必须登记并给状态；无关紧要的环境描写不必全部入档。
- **预伏笔**：写正文时顺手埋下的伏笔，补进 `foreshadowing` 表（状态 `PLANTED`，计划回收章可暂空但注明）。

### 5.3 更新顺序

`更新 project.json（章节状态/字数/新事实/伏笔/时间线/next_action）→ 更新 chapter-log.md → 更新受影响的人物/世界/地点/道具/plot/timeline 档案 → 必要条目写进 story-profile.md`。随后 `validate`；有错误先修复再交付/续写。

## 6. 跨会话恢复协议

适用于用户说「继续」「上次写到哪」或新会话只有项目目录时。

**恢复步骤：**

1. 读取 `project.json`（没有则读各 Markdown 档案），运行 `python scripts/story_project.py status <dir>` 或手动汇总。
2. 检查：阶段/规格；已确认事实；`AI 代定` 与 `待定/暂定`；最后完成章节与回执；`handoff.next_action` 与 `last_user_request`；待回收伏笔；输出选择。
3. 给用户 **1–3 行恢复确认**（除非用户说不要复述）：
   `已恢复《回声证词》：10 章×1000 字第一人称；已完成 CH-003；当前在第 4 章前，待定反派/最终反转；上次约定继续写 CH-004。`
4. 直接执行 `next_action` 或用户新的指令；若档案缺关键项，先问一个最小问题或用可逆假设并标 `待定/暂定`。
5. 不虚构档案中不存在的前情；若用户提到档案没有的事件，视为用户最新设定并更新档案（标 `已确认`）。

**不要做**：把整份档案贴回给用户；重新问「主角叫什么/什么视角」；因为恢复后上下文更长而悄悄改变文风、POV 或字数。

## 7. 导出、导入与迁移

- **导出**：打包整个项目目录（至少 `project.json` + 全部 `.md`）；`project.json` 可校验格式；补充 `README` 说明适用于哪个 Skill 版本和 schema_version。
- **导入**：先 `validate`；若 `schema_version` 较旧或字段缺失，补齐默认值但保留原始字段；不要静默丢弃新增字段。
- **从纯文本摘要恢复**：把用户提供的设定拆进对应字段，给每条标用户来源=`已确认`，推断项=`暂定`；缺失的 `project.json` 可以先用 Markdown 档案工作。
- **人工兜底**：没有 Python/文件访问时，用 `templates/` 在对话中维护同等信息，至少保留：规格、已确认事实、代定/待定、已完成章节回执、待回收伏笔、下一步。

## 8. 脚本使用与人工兜底

```bash
python scripts/story_project.py init story-projects/<slug> \
  --title "项目名" --slug <slug> --chapters 10 --chapter-words 1000 --total-words 10000 --pov first
python scripts/story_project.py status story-projects/<slug>
python scripts/story_project.py validate story-projects/<slug>
```

- `init` 创建目录、骨架档案与 `project.json`；不替用户填写故事内容。
- `status` 输出续作简报（阶段、规格、人物、下一章、未回收伏笔、待定项、handoff）。
- `validate` 退出码 0 表示无错误（警告不阻塞）；退出码 1 时先修复错误再续写。
- 工具不可用时，按本文件字段与规则人工维护，不因缺少脚本拒绝创作。
