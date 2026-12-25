# 贡献指南（Contributing）

感谢你愿意改进 Story Creator Studio。

## 可以贡献什么

- 修复 SKILL.md、references、templates、scripts 中的错误
- 新增或完善专业模块（例如新类型、工作流、视觉风格、工具适配）
- 增加完整示例、模板或验收场景
- 改进安装体验、校验器、测试与文档
- 报告缺陷、提出新功能建议或分享使用案例

重大改动（新增核心引擎、调整主流程、改变状态协议）建议先开 Issue 讨论方向，再提交 PR。

## 开发环境

本仓库的核心校验和脚本只依赖 Python 3.10+ 标准库：

```bash
git clone <your-fork-url>
cd story-creator-studio

python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

可选：安装 Node.js ≥ 22.20 后验证 `npx skills add` 兼容性：

```bash
npx skills add . --list --no-telemetry
```

## 内容规范

编辑 Skill 内容时请保持以下约定：

1. **用户控制优先**：不把可选流程写成强制问卷；不重复询问已知信息；不擅自覆盖已确认设定。
2. **状态术语一致**：`已确认 / AI 推荐 / AI 代定 / 暂定 / 待定 / 已修改`，不要新增混用标签。
3. **一级引用**：所有 `references/`、`templates/`、`examples/` 必须能从 `SKILL.md` 直接路由；不要把深层参考藏在嵌套引用里。
4. **YAML 可解析**：`SKILL.md` 的 frontmatter 必须能被标准 YAML 解析器读取；含 `: ` 的 `description` 必须使用引号或块标量。
5. **不编造工具能力**：未实际核实的工具参数、上限、专属语法或官方来源不得写成事实；未知项保留为槽位并标明需核对。
6. **模板字段稳定**：修改字段时同步相关 examples、测试和文档。
7. **不引入无关内容**：PR 保持聚焦，不混入格式化大改与行为变更；不要提交密钥、令牌、个人隐私或未授权受版权保护内容。

## 新增或修改参考模块

1. 在 `references/` 下新增或修改 `.md` 文件，以一级标题开头，包含用途、流程/字段、检查清单。
2. 确认文件从 `SKILL.md` 的路由表一级可达；如果它是主流程必需模块，同步 `scripts/validate_skill.py` 的必需清单。
3. 若涉及交互行为变化，补充或更新 `evals/evals.json` 与示例。
4. 运行校验和全部测试：

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

## 提交与 Pull Request

- 一个 PR 只做一件逻辑上的事；提交信息建议使用 `feat:`、`fix:`、`docs:`、`test:`、`chore:`。
- 更新相关文档；用户可见的重要变化请写入 [`CHANGELOG.md`](CHANGELOG.md) 的 `Unreleased`。
- PR 描述中说明：改了什么、为什么、如何验证、是否影响已有故事档案或输出行为。
- 提交前确认 `validate_skill.py` 与 21 项测试全部通过，且没有意外改动。

## 安全问题

请勿在公开 Issue 中披露安全漏洞；请按 [`SECURITY.md`](SECURITY.md) 私下报告。

## 许可

提交贡献即表示你同意你的贡献按本仓库的 [MIT License](LICENSE) 发布。
