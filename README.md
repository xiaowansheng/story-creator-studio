# Story Creator Studio

**AI 故事创作、影视编剧与动画制作导演 Skill。**

[功能](#功能) · [安装](#安装) · [使用](#使用) · [项目档案](#跨会话项目档案) · [文档](#文档) · [验证](#验证与测试) · [贡献](#贡献) · [License](#license)

Story Creator Studio 是一个模块化 Agent Skill：从故事灵感、人物、世界观、剧情和章节规划，延伸到小说正文、影视剧本、分镜、图片/视频提示词、2D/3D 动画、声音与后期制作方案。

它把创作主导权留给用户：可以推荐、探索、随机、自定义、跳过；只要小说就不附送分镜，只要动画就不强迫先写小说。

## 功能

| 引擎 | 能力 |
|---|---|
| 故事创意 | 灵感探索、类型融合、随机生成、自主策划 |
| 小说与影视编剧 | 人物、世界观、剧情、伏笔、章节规划、小说正文、影视剧本、系列短剧适配 |
| 故事管理 | 状态账本、修改影响检查、时间线、伏笔回收、跨会话恢复 |
| 视觉与动画 | 视觉设定、图片提示词、视频提示词、分镜、2D/3D 动画、角色动作、运镜、特效 |
| 制作与输出 | 配音、音效、音乐、剪辑、转场、调色、字幕；按需选择，不捆绑输出 |

**设计原则**

- **五种交互模式**：AI 推荐、灵感探索、随机生成、自定义创作、跳过 / AI 代选。
- **12 个非强制阶段**：可跳转、合并、跳过、回退，不把创作变成固定问卷。
- **状态可见**：`已确认 / AI 推荐 / AI 代定 / 暂定 / 待定 / 已修改`，推荐不会被冒充为用户确认。
- **修改先查影响**：改动已确认设定时，同步检查人物过去、关系、世界观、冲突、大纲、伏笔、已写正文与视觉资产。
- **连续性优先**：按章维护档案与回执；跨会话时从保存的 Story Profile、Character Bible、Timeline、Chapter Log 等恢复。
- **专业模块独立**：小说、剧本、分镜、提示词、动画与声音各自专业，工具适配不编造能力。

## 安装

要求：

- 使用 `npx skills add`：Node.js ≥ 22.20
- 使用 `scripts/` 与测试：Python 3.10+（仅标准库）
- 仅使用 Skill：任何支持读取目录/文件的 Agent 均可

### 方式 1：`npx skills add`（推荐）

在仓库父目录执行：

```bash
# 先查看可安装的 Skill（不写入文件）
npx skills add ./story-creator-studio --list

# 安装到当前项目：.agents/skills/story-creator-studio/ + skills-lock.json
npx skills add ./story-creator-studio \
  --skill story-creator-studio -a opencode --copy -y

# 安装到用户级：~/.agents/skills/story-creator-studio/
npx skills add ./story-creator-studio \
  --skill story-creator-studio -g -a opencode --copy -y
```

发布到 GitHub 后可直接用仓库名安装（将 `OWNER` 换成仓库所属用户或组织）：

```bash
npx skills add OWNER/story-creator-studio \
  --skill story-creator-studio -a opencode --copy -y
```

- 未指定 `-a` 时，CLI 会检测本机 Agent；也可改为 `-a claude-code` 等，或加 `-y` 非交互安装。
- 从本地路径安装会复制整个目录；从 Git 仓库安装时，`.gitignore` 中的 `dist/` 不会带入。

### 方式 2：手动放入发现目录

```bash
# 从仓库父目录复制到共享技能库
mkdir -p ~/.agents/skills
cp -R story-creator-studio ~/.agents/skills/story-creator-studio
```

| 运行时 | 常见发现路径 |
|---|---|
| OpenCode | 全局 `~/.config/opencode/skills/`、`~/.agents/skills/`、`~/.claude/skills/`；项目 `.opencode/skills/`、`.agents/skills/`、`.claude/skills/` |
| Claude Code | 个人 `~/.claude/skills/<name>/SKILL.md`；项目 `.claude/skills/<name>/SKILL.md` |
| Codex / 共享生态 | `~/.codex/skills/`、`~/.agents/skills/`（按当前环境约定） |

> 使用 OpenCode 时，避免在 `~/.agents/skills` 与 `~/.claude/skills` 同时放置同名技能，以免重复发现。

### 方式 3：不安装，直接读取

把本目录路径提供给 Agent，让它读取 [`SKILL.md`](SKILL.md) 即可。

## 使用

新会话中直接描述需求。首次触发时，Agent 会读取 [`SKILL.md`](SKILL.md)，再按任务加载相关 `references/` 模块。

```text
我想写一个电影感的科幻悬疑中篇，先给我几个方向。
主角你定，不用问我，最后只要小说正文。
给《雾港钟声》第 3 章写一场剧本，再配 3 个分镜。
只要 15 秒 3D 动画分镜和中英提示词：雨夜霓虹巷，女黑客跳下屋顶抢芯片。
把主角从修钟匠改成警局档案员，告诉我哪些地方要改。
继续上次的项目。
```

完整示例见 [`examples/`](examples)：

- [`fantasy-story-example.md`](examples/fantasy-story-example.md)：从零灵感 → 自主策划 → 第一章与回执
- [`mystery-story-example.md`](examples/mystery-story-example.md)：修改主角 → 影响检查 → 剧本与分镜
- [`animation-production-example.md`](examples/animation-production-example.md)：15 秒 3D 动画分镜、提示词、声音与后期

## 跨会话项目档案

长篇、系列或跨会话项目可以用 `scripts/story_project.py` 建立可读、可校验的档案目录：

```bash
# 新建项目（可选指定规格）
python3 scripts/story_project.py init story-projects/my-story \
  --title "项目名" --slug my-story \
  --chapters 12 --chapter-words 1200 --total-words 14400 --pov first

# 查看续作简报（阶段、规格、人物、下一章、待回收伏笔、待定项）
python3 scripts/story_project.py status story-projects/my-story

# 校验状态、引用、字数与预算
python3 scripts/story_project.py validate story-projects/my-story
```

项目目录包含 `project.json` 与 10 份 Markdown 档案（Story Profile、Character/World/Location/Object Bible、Relationship Map、Plot Bible、Foreshadowing、Timeline、Chapter Log），以及 `chapters/`、`outputs/`。

- 规范见 [`references/story-continuity.md`](references/story-continuity.md)，字段模板见 [`templates/`](templates)。
- `validate` 检查：状态合法、ID 唯一、人物/地点/道具/伏笔/时间线引用存在、已完结章节字数在目标 70%–130%、章节规划总字数不超过总字数 110%，并提示规格三值不匹配。
- 没有文件系统或 Python 时，可按模板在对话中维护同等状态；脚本不是使用前提。

## 仓库结构

```text
story-creator-studio/
├── SKILL.md              # 主文件：角色、底线、交互模式、12 阶段、状态与路由
├── references/           # 22 个按需加载的专业参考模块
├── templates/            # 13 个输出模板
├── examples/             # 3 个完整工作流示例
├── scripts/              # story_project.py、validate_skill.py（Python 标准库）
├── tests/                # 21 项自动化测试
├── evals/                # 16 个验收场景、基线、评测输出与评分
├── docs/                 # 实现计划、基线笔记、验收报告
├── .github/              # CI、Issue 模板、PR 模板
├── CHANGELOG.md          # 版本变更记录
├── CONTRIBUTING.md       # 贡献指南
├── SECURITY.md           # 安全策略
└── CODE_OF_CONDUCT.md    # 行为准则
```

## 文档

- [`SKILL.md`](SKILL.md) — 主入口与完整路由表
- [`CHANGELOG.md`](CHANGELOG.md) — 版本历史
- [`evals/README.md`](evals/README.md) — 评测方法与场景说明
- [`docs/verification/acceptance-report.md`](docs/verification/acceptance-report.md) — 验收报告、基线与改进记录
- [`docs/verification/baseline-notes.md`](docs/verification/baseline-notes.md) — 无 Skill 基线观察
- [`docs/superpowers/plans/2026-12-26-story-creator-studio.md`](docs/superpowers/plans/2026-12-26-story-creator-studio.md) — 实现计划

## 验证与测试

```bash
# Skill 结构、frontmatter、路由、链接、占位符与评测清单
python3 scripts/validate_skill.py

# 脚本、包完整性、规范词汇覆盖
python3 -m unittest discover -s tests -v

# 汇总 16 个验收场景的评分
python3 evals/collect_grades.py evals/iteration-1
```

当前结果（2026-12-26）：

| 验证项 | 结果 |
|---|---|
| 结构校验 | 通过：`SKILL.md` 319 行；references 22/22、templates 13/13、examples 3/3 全部一级路由 |
| 单元测试 | 21/21 通过 |
| 验收场景 | 16/16 PASS，77/77 条断言通过 |
| 干净目录复测 | 工具适配场景 PASS，5/5 条断言 |
| `npx skills add` | 通过：发现 1 个 Skill；临时项目安装成功并生成 lockfile |

CI 会在 Python 3.10 与 3.12 上运行结构校验与测试。

## 兼容性与工具边界

- Skill 提供指令、知识、流程、模板与提示词，不直接生成最终图片/视频/音频文件，也不提供永久在线数据库。
- 长期项目资料保存在本地故事档案；复制或打包项目目录即可导出/迁移。
- 指定 AI 工具时（Runway、可灵、Sora、Veo、Midjourney、TTS/音乐工具、3D/剪辑软件等），只依据实际可核实的文档适配；不编造参数、时长上限、专属语法或官方来源，未知项保留为待填槽位。
- 生成式提示词的实际效果取决于目标模型；本包通过稳定锚点、时长核对、起止状态、负面词与连续性字段提高可执行性。
- `.skill` 是分发/归档用 ZIP 包，不会自动安装到本地 Agent；本地使用请通过 `npx skills add`、手动放置目录，或直接读取 `SKILL.md`。

## 贡献

欢迎 Issue 与 Pull Request，尤其是新的参考模块、示例、模板、验收场景与工具适配。

- 阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md) 了解开发环境、内容规范与 PR 流程
- 参与社区前请遵守 [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)
- 安全漏洞请按 [`SECURITY.md`](SECURITY.md) 私下报告，不要公开披露
- 使用 GitHub Issue 模板提交 Bug 或功能建议

提交 PR 前请确保：

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

## License

[MIT License](LICENSE) © 2026 Story Creator Studio contributors
