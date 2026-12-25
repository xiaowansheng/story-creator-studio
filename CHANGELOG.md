# Changelog

本文件记录 Story Creator Studio 的重要变更。格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本遵循 [Semantic Versioning](https://semver.org/lang/zh-CN/)。

## [Unreleased]

暂无。

## [1.0.0] - 2026-12-26

首个公开版本。

### Added

- 主 Skill 文件 `SKILL.md`：五种角色、十条底线、五种交互模式、12 个非强制阶段、状态协议、输出控制、质量门与一级路由表
- 22 个专业参考模块：交互系统、故事创意、类型、结构、人物、世界观、剧情、影视写作、连续性、质量控制、视觉设计、图片/视频提示词、2D/3D 动画、角色动作、运镜、特效、分镜、声音、后期、工具适配
- 13 个输出模板：故事/人物/世界/地点档案、故事大纲、章节规划、章节回执、分镜、图片/视频/动画/声音提示词、制作方案
- 3 个完整工作流示例：奇幻全流程、悬疑改设定与剧本分镜、15 秒 3D 动画制作方案
- 2 个 Python 标准库脚本：`story_project.py`（项目档案 init/status/validate）与 `validate_skill.py`
- 21 项自动化测试与 16 个验收场景（77 条断言），另含无 Skill 基线与干净目录复测
- `npx skills add` 安装支持
- 开源协作文件：MIT License、贡献指南、行为准则、安全策略、变更日志、Issue/PR 模板与 CI 工作流

### Fixed

- 为 `SKILL.md` 的 `description` 添加 YAML 引号，修复 `npx skills add` 的 YAML 解析错误
- `story_project.py status` 兼容 `stage.completed` 中包含数字阶段编号的情况
- 统一 `tool-adaptation.md` 的示例与来源核实规则，避免把未核实的工具能力或来源写成事实

### Documentation

- 重整 README，明确安装、使用、项目档案、验证结果、能力边界与贡献入口
- 验收报告记录基线观察、评测限制、复测结果与残留风险

[Unreleased]: #unreleased
[1.0.0]: #100---2026-12-26
