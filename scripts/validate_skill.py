#!/usr/bin/env python3
"""Validate the story-creator-studio skill package.

Checks required files, frontmatter, one-level routing from SKILL.md, local
Markdown links, placeholder leaks, and the acceptance-eval manifest.
Standard library only.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_REFERENCES = [
    "interaction-system.md",
    "story-ideas.md",
    "story-types.md",
    "story-structure.md",
    "character-design.md",
    "world-building.md",
    "plot-design.md",
    "cinematic-writing.md",
    "story-continuity.md",
    "visual-design.md",
    "image-prompt-guide.md",
    "video-prompt-guide.md",
    "animation-2d.md",
    "animation-3d.md",
    "character-animation.md",
    "camera-movement.md",
    "visual-effects.md",
    "storyboard-guide.md",
    "audio-design.md",
    "post-production.md",
    "tool-adaptation.md",
    "quality-control.md",
]

REQUIRED_TEMPLATES = [
    "story-profile.md",
    "character-profile.md",
    "world-profile.md",
    "location-profile.md",
    "story-outline.md",
    "chapter-outline.md",
    "chapter-record.md",
    "storyboard.md",
    "image-prompts.md",
    "video-prompts.md",
    "animation-prompts.md",
    "audio-prompts.md",
    "production-plan.md",
]

REQUIRED_EXAMPLES = [
    "fantasy-story-example.md",
    "mystery-story-example.md",
    "animation-production-example.md",
]

REQUIRED_SKILL_TERMS = [
    "五种交互模式",
    "AI 推荐",
    "灵感探索",
    "随机生成",
    "自定义创作",
    "跳过",
    "已确认",
    "AI 代定",
    "暂定",
    "待定",
    "已修改",
    "正式故事创作",
    "输出选择",
    "连续性",
    "路由",
    "quality-control.md",
    "story-continuity.md",
    "interaction-system.md",
]

DESIGN_CRITERIA = [
    "从零开始创作",
    "用户不想选择",
    "用户指定类型",
    "用户随机生成",
    "用户跳过阶段",
    "用户修改主角",
    "长篇故事创作",
    "只需要小说",
    "只需要动画",
    "选择多种输出",
    "更换 AI 工具",
    "跨会话继续",
]

PLACEHOLDER_RE = re.compile(r"\b(?:TBD|TODO|FIXME|PLACEHOLDER|LOREM IPSUM)\b|待补充", re.I)
REQUIRED_HEADING_KEYWORDS = ("## ",)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def nonempty_lines(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.strip())


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        return {}, text
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta, match.group(2)


def check_local_links(md_file: Path, errors: list[str]) -> None:
    text = md_file.read_text(encoding="utf-8")
    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
        target = match.group(1).strip().split()[0]
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if not target:
            continue
        resolved = (md_file.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{rel(md_file)}: broken local link -> {target}")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    skill = ROOT / "SKILL.md"
    if not skill.exists():
        errors.append("missing SKILL.md")
        print("FAIL: missing SKILL.md")
        return 1

    skill_text = skill.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(skill_text)
    if not meta:
        errors.append("SKILL.md: missing or invalid YAML frontmatter")
    if meta.get("name") != "story-creator-studio":
        errors.append("SKILL.md: frontmatter name must be 'story-creator-studio'")
    if not re.fullmatch(r"[a-z0-9-]+", meta.get("name", "")):
        errors.append("SKILL.md: name must use lowercase letters, digits, hyphens only")
    desc = meta.get("description", "")
    if not desc:
        errors.append("SKILL.md: missing description")
    else:
        if len(desc) > 1024:
            errors.append(f"SKILL.md: description is {len(desc)} chars (max 1024)")
        if not desc.lower().startswith("use when"):
            warnings.append("SKILL.md: description does not start with 'Use when'")
        if len(desc) > 650:
            warnings.append(f"SKILL.md: description is long ({len(desc)} chars); keep triggers tight")

    # The built-in parser above is intentionally simple; real YAML parsers
    # (e.g. `npx skills add`) reject plain scalars containing ": ". Guard the
    # description so the skill stays installable by standard CLI tools.
    fm_match = re.match(r"^---\n(.*?)\n---\n", skill_text, re.S)
    if fm_match:
        for line in fm_match.group(1).splitlines():
            if not line.startswith("description:"):
                continue
            raw_value = line.split(":", 1)[1].strip()
            if raw_value and raw_value[0] not in "'\"|>":
                if re.search(r":\s", raw_value):
                    errors.append(
                        "SKILL.md: description is an unquoted YAML scalar containing ': ' "
                        "(quote it or use a block scalar; `npx skills add` cannot parse it)"
                    )
                elif raw_value.startswith(("'", '"')) and len(raw_value) > 1 and not raw_value.endswith(raw_value[0]):
                    errors.append("SKILL.md: description has an unterminated YAML quote")
            elif raw_value.startswith(("'", '"')) and not raw_value.endswith(raw_value[0]):
                errors.append("SKILL.md: description has an unterminated YAML quote")

    skill_lines = len(skill_text.splitlines())
    if skill_lines > 500:
        errors.append(f"SKILL.md: {skill_lines} lines (max 500; split into references)")
    elif skill_lines > 360:
        warnings.append(f"SKILL.md: {skill_lines} lines (target <= 360 for token efficiency)")

    for term in REQUIRED_SKILL_TERMS:
        if term not in body:
            errors.append(f"SKILL.md: missing required concept/term -> {term}")

    if not any(line.startswith(h) for line in body.splitlines() for h in REQUIRED_HEADING_KEYWORDS):
        errors.append("SKILL.md: no markdown section headings found")

    groups = {
        "references": REQUIRED_REFERENCES,
        "templates": REQUIRED_TEMPLATES,
        "examples": REQUIRED_EXAMPLES,
    }
    for folder, names in groups.items():
        for name in names:
            path = ROOT / folder / name
            if not path.exists():
                errors.append(f"missing {folder}/{name}")
                continue
            text = path.read_text(encoding="utf-8")
            if not text.lstrip().startswith("# "):
                errors.append(f"{folder}/{name}: must start with an H1 title")
            lines = nonempty_lines(text)
            if lines < 10:
                errors.append(f"{folder}/{name}: too thin ({lines} non-empty lines)")
            elif folder == "references" and lines < 35:
                warnings.append(f"{folder}/{name}: only {lines} non-empty lines; verify depth")
            if folder == "references" and len(text.splitlines()) > 100 and "目录" not in text and "Contents" not in text:
                warnings.append(f"{folder}/{name}: >100 lines without a table of contents")
            if f"{folder}/{name}" not in body:
                errors.append(f"SKILL.md: {folder}/{name} is not routed from the main file (one-level rule)")
            for match in PLACEHOLDER_RE.finditer(text):
                errors.append(f"{folder}/{name}: unfinished placeholder marker -> {match.group(0)}")
            check_local_links(path, errors)

    # Verify every explicit path token in SKILL.md exists.
    for match in re.finditer(r"(references|templates|examples|scripts)/[A-Za-z0-9_.-]+", body):
        token = match.group(0).rstrip(".,;:)")
        if not (ROOT / token).exists():
            errors.append(f"SKILL.md: routed path does not exist -> {token}")

    # Eval manifest.
    evals_path = ROOT / "evals" / "evals.json"
    if not evals_path.exists():
        errors.append("missing evals/evals.json")
    else:
        try:
            data = json.loads(evals_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"evals/evals.json: invalid JSON: {exc}")
            data = {}
        evals = data.get("evals", [])
        if data.get("skill_name") != "story-creator-studio":
            errors.append("evals/evals.json: skill_name must be 'story-creator-studio'")
        if len(evals) < 13:
            errors.append(f"evals/evals.json: expected >= 13 evals, found {len(evals)}")
        ids = [e.get("id") for e in evals]
        if len(ids) != len(set(ids)):
            errors.append("evals/evals.json: duplicate eval ids")
        for item in evals:
            for key in ("id", "name", "criterion", "prompt", "expected", "assertions"):
                if not item.get(key):
                    errors.append(f"evals/evals.json: {item.get('id', '?')} missing {key}")
            if not isinstance(item.get("assertions", []), list) or len(item.get("assertions", [])) < 3:
                errors.append(f"evals/evals.json: {item.get('id', '?')} needs >= 3 assertions")
        criteria_blob = "\n".join(e.get("criterion", "") for e in evals)
        for criterion in DESIGN_CRITERIA:
            if criterion not in criteria_blob:
                errors.append(f"evals/evals.json: design criterion not covered -> {criterion}")

    # Optional test/docs links are not part of the runtime package contract.
    for path in (ROOT / "README.md",):
        if path.exists():
            check_local_links(path, errors)

    ref_count = sum(1 for n in REQUIRED_REFERENCES if (ROOT / "references" / n).exists())
    tpl_count = sum(1 for n in REQUIRED_TEMPLATES if (ROOT / "templates" / n).exists())
    ex_count = sum(1 for n in REQUIRED_EXAMPLES if (ROOT / "examples" / n).exists())
    print(f"SKILL.md: {skill_lines} lines, description {len(desc)} chars")
    print(f"coverage: references {ref_count}/{len(REQUIRED_REFERENCES)}, templates {tpl_count}/{len(REQUIRED_TEMPLATES)}, examples {ex_count}/{len(REQUIRED_EXAMPLES)}")
    if warnings:
        print(f"warnings: {len(warnings)}")
        for warning in warnings:
            print(f"  WARN  {warning}")
    if errors:
        print(f"errors: {len(errors)}")
        for error in errors:
            print(f"  FAIL  {error}")
        return 1
    print("OK: skill package passed structural validation")
    return 0


if __name__ == "__main__":
    sys.exit(main())
