#!/usr/bin/env python3
"""Create, resume, and validate a Story Creator Studio project archive.

Usage:
    python scripts/story_project.py init <dir> --title "..." [options]
    python scripts/story_project.py status <dir>
    python scripts/story_project.py validate <dir>

Standard library only. The archive is deliberately plain files so it can be
read, edited, exported, and versioned by a human or an agent.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 1

STAGES = [
    "灵感与故事主题",
    "故事类型与题材",
    "故事规格与结构",
    "主角设计",
    "配角与反派设计",
    "世界观与背景设定",
    "核心剧情设计",
    "叙事风格与创作风格",
    "完整故事大纲",
    "章节规划",
    "最终故事方案确认",
    "正式故事创作",
]

STATUS_LABELS = {
    "CONFIRMED": "已确认",
    "AI_SUGGESTED": "AI 推荐",
    "AI_DECIDED": "AI 代定",
    "PROVISIONAL": "暂定",
    "OPEN": "待定",
    "SUPERSEDED": "已修改",
}
ALLOWED_STATUSES = set(STATUS_LABELS)
CHAPTER_STATUSES = {"PLANNED", "DRAFT", "DONE", "REVISED"}
FS_STATUSES = {"PLANNED", "PLANTED", "REINFORCED", "PAID_OFF", "ABANDONED"}
ROLES = {
    "protagonist", "supporting", "antagonist", "ally", "mentor",
    "rival", "mystery", "minor",
}
TOP_LEVEL_KEYS = [
    "schema_version", "title", "slug", "language", "created_at", "updated_at",
    "stage", "spec", "settings", "characters", "world", "relationships",
    "plot", "foreshadowing", "chapters", "timeline", "output_selection",
    "handoff", "history",
]
ID_PATTERNS = {
    "CHAR": re.compile(r"^CHAR-\d{3}$"),
    "LOC": re.compile(r"^LOC-\d{3}$"),
    "OBJ": re.compile(r"^OBJ-\d{3}$"),
    "FS": re.compile(r"^FS-\d{3}$"),
    "CH": re.compile(r"^CH-\d{3}$"),
    "RULE": re.compile(r"^RULE-\d{3}$"),
    "ORG": re.compile(r"^ORG-\d{3}$"),
    "TL": re.compile(r"^TL-\d{3}$"),
    "SET": re.compile(r"^SET-\d{3}$"),
    "CHG": re.compile(r"^CHG-\d{3}$"),
}

ARCHIVE_SKELETONS = {
    "story-profile.md": "# 故事档案｜{title}\n\n> 状态标签：已确认 / AI 推荐 / AI 代定 / 暂定 / 待定 / 已修改。完整字段见 `templates/story-profile.md` 与 `project.json`。\n\n## 基本信息\n- 故事名称：{title}\n- 当前阶段：1/12 灵感与故事主题\n\n## 核心\n- 核心概念：\n- 故事主题：\n- 核心冲突：\n\n## 创作状态\n- 已确认：\n- AI 代定：\n- 暂定：\n- 待定：\n",
    "character-bible.md": "# 人物档案库｜{title}\n\n> 每个有名字的角色使用 `CHAR-###` 编号与 `templates/character-profile.md` 字段；同时更新 `project.json.characters`。\n\n（尚无人物）\n",
    "world-bible.md": "# 世界观档案｜{title}\n\n> 规则写清「规则—代价—限制—例外—后果」；同时更新 `project.json.world.rules`。详见 `templates/world-profile.md`。\n\n（尚无世界规则）\n",
    "relationship-map.md": "# 人物关系图｜{title}\n\n| 角色 A | 角色 B | 表层关系 | 真实张力 | 隐藏信息 | 变化走向 | 状态 |\n|---|---|---|---|---|---|---|\n\n（尚无关系记录）\n",
    "location-bible.md": "# 地点档案｜{title}\n\n> 每个主要地点使用 `LOC-###` 与 `templates/location-profile.md`；同时更新 `project.json.world.locations`。\n\n（尚无地点）\n",
    "object-bible.md": "# 道具档案｜{title}\n\n> 重要道具使用 `OBJ-###`，记录外形、功能、剧情作用、当前持有者与流转；同时更新 `project.json.world.objects`。\n\n（尚无道具）\n",
    "plot-bible.md": "# 剧情档案｜{title}\n\n> 主线、支线、冲突、转折、伏笔与结局。详见 `templates/story-outline.md`；结构化摘要见 `project.json.plot`。\n\n（尚无剧情）\n",
    "foreshadowing.md": "# 伏笔账本｜{title}\n\n| FS ID | 伏笔 | 埋设章 | 强化/误导 | 计划回收 | 回收方式 | 状态 |\n|---|---|---|---|---|---|---|\n\n（尚无伏笔）\n",
    "timeline.md": "# 时间线｜{title}\n\n> 同时区分故事内时间与叙事顺序。同步 `project.json.timeline`。\n\n| TL ID | 章节 | 故事内时间 | 事件 | 状态 |\n|---|---|---|---|---|\n\n（尚无事件）\n",
    "chapter-log.md": "# 章节记录｜{title}\n\n> 每章完成后填写 `templates/chapter-record.md` 的精简回执：字数、新增事实、伏笔、结尾状态、下一章钩子。同步 `project.json.chapters`。\n\n（尚无章节）\n",
}


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def empty_project(title: str, slug: str, args: argparse.Namespace) -> dict[str, Any]:
    stamp = now_iso()
    spec_values_given = any(
        getattr(args, name, None) not in (None, "")
        for name in ("total_words", "chapters", "chapter_words", "pov", "structure", "audience", "pacing")
    )
    project: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "title": title,
        "slug": slug,
        "language": getattr(args, "language", None) or "zh-CN",
        "created_at": stamp,
        "updated_at": stamp,
        "stage": {"current": 1, "name": STAGES[0], "completed": []},
        "spec": {
            "status": "CONFIRMED" if spec_values_given else "OPEN",
            "total_words": getattr(args, "total_words", None),
            "chapters": getattr(args, "chapters", None),
            "chapter_words": getattr(args, "chapter_words", None),
            "length_tier": "",
            "pov": getattr(args, "pov", None) or "",
            "structure": getattr(args, "structure", None) or "",
            "audience": getattr(args, "audience", None) or "",
            "pacing": getattr(args, "pacing", None) or "",
            "style": [],
        },
        "settings": [],
        "characters": [],
        "world": {"rules": [], "factions": [], "locations": [], "objects": []},
        "relationships": [],
        "plot": {
            "status": "OPEN", "premise": "", "goal": "", "conflict": "",
            "turning_point": "", "climax": "", "resolution": "", "theme": "",
        },
        "foreshadowing": [],
        "chapters": [],
        "timeline": [],
        "output_selection": {"selected": [], "mode": "", "depth": "", "language": ""},
        "handoff": {
            "next_action": "阶段 1：生成 5–8 个故事创意，或按用户想法进入策划",
            "last_user_request": "",
            "notes": "",
        },
        "history": [],
    }
    return project


def cmd_init(args: argparse.Namespace) -> int:
    target = Path(args.dir).expanduser()
    if (target / "project.json").exists():
        print(f"ERROR: project already initialized: {target / 'project.json'}", file=sys.stderr)
        return 1
    title = (args.title or "").strip() or target.name
    slug = (args.slug or "").strip() or re.sub(r"[^a-z0-9]+", "-", target.name.lower()).strip("-") or "story"

    spec_pairs = [("chapters", "chapters"), ("chapter-words", "chapter_words"), ("total-words", "total_words")]
    for flag, attr in spec_pairs:
        value = getattr(args, attr, None)
        if value is not None and value <= 0:
            print(f"ERROR: --{flag} must be a positive integer", file=sys.stderr)
            return 1

    target.mkdir(parents=True, exist_ok=True)
    (target / "chapters").mkdir(exist_ok=True)
    (target / "outputs").mkdir(exist_ok=True)
    project = empty_project(title, slug, args)
    (target / "project.json").write_text(
        json.dumps(project, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    for filename, template in ARCHIVE_SKELETONS.items():
        (target / filename).write_text(template.format(title=title), encoding="utf-8")

    print(f"已创建故事项目：{target}")
    print(f"  project.json + {len(ARCHIVE_SKELETONS)} 份 Markdown 档案 + chapters/ + outputs/")
    print("下一步：填写档案，运行 validate 检查，运行 status 查看续作简报。")
    return 0


def _check_status(value: Any, where: str, errors: list[str], allowed: set[str] | None = None) -> None:
    allowed = allowed or ALLOWED_STATUSES
    if value not in allowed:
        errors.append(f"INVALID STATUS at {where}: {value!r} (allowed: {', '.join(sorted(allowed))})")


def _check_id(value: Any, prefix: str, where: str, errors: list[str], seen: set[str]) -> None:
    pattern = ID_PATTERNS[prefix]
    if not isinstance(value, str) or not pattern.match(value):
        errors.append(f"INVALID ID at {where}: {value!r} (expected {prefix}-###)")
        return
    if value in seen:
        errors.append(f"DUPLICATE ID at {where}: {value}")
    seen.add(value)


def _is_positive_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def validate_project(project: Any) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(project, dict):
        return ["PROJECT ROOT must be a JSON object"], warnings

    for key in TOP_LEVEL_KEYS:
        if key not in project:
            errors.append(f"MISSING TOP-LEVEL KEY: {key}")
    if project.get("schema_version") != SCHEMA_VERSION:
        warnings.append(f"schema_version is {project.get('schema_version')!r}, expected {SCHEMA_VERSION}")
    if not isinstance(project.get("title"), str) or not project.get("title", "").strip():
        errors.append("TITLE must be a non-empty string")
    if not isinstance(project.get("slug"), str) or not project.get("slug", "").strip():
        errors.append("SLUG must be a non-empty string")

    # Stage
    stage = project.get("stage")
    if not isinstance(stage, dict):
        errors.append("STAGE must be an object")
    else:
        current = stage.get("current")
        if not isinstance(current, int) or isinstance(current, bool) or not (1 <= current <= len(STAGES)):
            errors.append(f"STAGE CURRENT must be 1..{len(STAGES)}")
        elif stage.get("name") != STAGES[current - 1]:
            warnings.append(f"STAGE NAME mismatch for stage {current}: {stage.get('name')!r}")

    # Spec
    spec = project.get("spec")
    if not isinstance(spec, dict):
        errors.append("SPEC must be an object")
        spec = {}
    else:
        _check_status(spec.get("status", "OPEN"), "spec.status", errors)
        for field in ("total_words", "chapters", "chapter_words"):
            value = spec.get(field)
            if value is not None and not _is_positive_int(value):
                errors.append(f"SPEC {field} must be a positive integer or null")
        total = spec.get("total_words")
        chapters_n = spec.get("chapters")
        per_chapter = spec.get("chapter_words")
        if _is_positive_int(total) and _is_positive_int(chapters_n) and _is_positive_int(per_chapter):
            expected = chapters_n * per_chapter
            ratio = abs(expected - total) / total
            if ratio > 0.10:
                warnings.append(
                    f"SPEC WORD MATH: {chapters_n} chapters x {per_chapter} words = {expected}, "
                    f"which differs from total_words={total} by {ratio:.0%} (must be checked/adjusted in story profile)"
                )

    # Helper collections for references
    char_ids: set[str] = set()
    loc_ids: set[str] = set()
    obj_ids: set[str] = set()
    fs_ids: set[str] = set()
    chapter_ids: set[str] = set()
    chapter_numbers: dict[int, str] = {}

    # Settings
    settings = project.get("settings", [])
    if not isinstance(settings, list):
        errors.append("SETTINGS must be a list")
        settings = []
    for i, item in enumerate(settings):
        if not isinstance(item, dict):
            errors.append(f"SETTINGS[{i}] must be an object")
            continue
        _check_status(item.get("status"), f"settings[{i}].status", errors)
        if "id" in item:
            _check_id(item["id"], "SET", f"settings[{i}].id", errors, set())

    # Characters
    characters = project.get("characters", [])
    if not isinstance(characters, list):
        errors.append("CHARACTERS must be a list")
        characters = []
    for i, char in enumerate(characters):
        if not isinstance(char, dict):
            errors.append(f"CHARACTERS[{i}] must be an object")
            continue
        for field in ("id", "name", "role", "status"):
            if field not in char:
                errors.append(f"CHARACTERS[{i}] MISSING FIELD: {field}")
        _check_id(char.get("id"), "CHAR", f"characters[{i}].id", errors, char_ids)
        if char.get("role") not in ROLES:
            errors.append(f"INVALID ROLE at characters[{i}]: {char.get('role')!r}")
        _check_status(char.get("status"), f"characters[{i}].status", errors)
        if not isinstance(char.get("name"), str) or not char.get("name", "").strip():
            errors.append(f"CHARACTER {char.get('id', i)} needs a non-empty name")

    # World
    world = project.get("world", {})
    if not isinstance(world, dict):
        errors.append("WORLD must be an object")
        world = {}
    for section, prefix in (("rules", "RULE"), ("factions", "ORG"), ("locations", "LOC"), ("objects", "OBJ")):
        items = world.get(section, [])
        if not isinstance(items, list):
            errors.append(f"WORLD.{section} must be a list")
            continue
        seen: set[str] = set()
        for i, item in enumerate(items):
            where = f"world.{section}[{i}]"
            if not isinstance(item, dict):
                errors.append(f"{where} must be an object")
                continue
            if section != "factions" or "id" in item:
                if "id" not in item:
                    errors.append(f"{where} MISSING FIELD: id")
                else:
                    _check_id(item.get("id"), prefix, f"{where}.id", errors, seen)
            if "status" in item:
                _check_status(item.get("status"), f"{where}.status", errors)
            if section == "locations" and isinstance(item.get("id"), str):
                loc_ids.add(item["id"])
            if section == "objects" and isinstance(item.get("id"), str):
                obj_ids.add(item["id"])
        if section == "locations":
            valid_ids = {x.get("id") for x in items if isinstance(x, dict)}
            loc_ids = {x for x in valid_ids if isinstance(x, str)}
        if section == "objects":
            valid_ids = {x.get("id") for x in items if isinstance(x, dict)}
            obj_ids = {x for x in valid_ids if isinstance(x, str)}

    # Relationships
    relationships = project.get("relationships", [])
    if not isinstance(relationships, list):
        errors.append("RELATIONSHIPS must be a list")
        relationships = []
    for i, rel in enumerate(relationships):
        if not isinstance(rel, dict):
            errors.append(f"RELATIONSHIPS[{i}] must be an object")
            continue
        if rel.get("from") not in char_ids:
            errors.append(f"DANGLING RELATIONSHIP: from {rel.get('from')!r} not in characters")
        if rel.get("to") not in char_ids:
            errors.append(f"DANGLING RELATIONSHIP: to {rel.get('to')!r} not in characters")
        if "status" in rel:
            _check_status(rel.get("status"), f"relationships[{i}].status", errors)

    # Plot
    plot = project.get("plot")
    if not isinstance(plot, dict):
        errors.append("PLOT must be an object")
    else:
        _check_status(plot.get("status", "OPEN"), "plot.status", errors)

    # Foreshadowing
    foreshadowing = project.get("foreshadowing", [])
    if not isinstance(foreshadowing, list):
        errors.append("FORESHADOWING must be a list")
        foreshadowing = []
    for i, fs in enumerate(foreshadowing):
        where = f"foreshadowing[{i}]"
        if not isinstance(fs, dict):
            errors.append(f"{where} must be an object")
            continue
        for field in ("id", "label", "status"):
            if field not in fs:
                errors.append(f"{where} MISSING FIELD: {field}")
        _check_id(fs.get("id"), "FS", f"{where}.id", errors, fs_ids)
        _check_status(fs.get("status"), f"{where}.status", errors, FS_STATUSES)
        if isinstance(fs.get("id"), str):
            fs_ids.add(fs["id"])
        for field in ("planted_chapter", "payoff_chapter"):
            value = fs.get(field)
            if value is not None and not (isinstance(value, int) and not isinstance(value, bool) and value > 0):
                errors.append(f"INVALID CHAPTER NUMBER at {where}.{field}: {value!r}")
        if isinstance(fs.get("reinforced_chapters"), list):
            for n in fs["reinforced_chapters"]:
                if not (isinstance(n, int) and not isinstance(n, bool) and n > 0):
                    errors.append(f"INVALID CHAPTER NUMBER at {where}.reinforced_chapters: {n!r}")

    # Chapters
    chapters = project.get("chapters", [])
    if not isinstance(chapters, list):
        errors.append("CHAPTERS must be a list")
        chapters = []
    spec_chapters = spec.get("chapters") if isinstance(spec, dict) else None
    planned_total = 0
    for i, ch in enumerate(chapters):
        where = f"chapters[{i}]"
        if not isinstance(ch, dict):
            errors.append(f"{where} must be an object")
            continue
        for field in ("id", "number", "title", "status", "target_words"):
            if field not in ch or ch.get(field) in (None, ""):
                errors.append(f"CHAPTER {ch.get('id', i)} MISSING FIELD: {field}")
        _check_id(ch.get("id"), "CH", f"{where}.id", errors, chapter_ids)
        if isinstance(ch.get("id"), str):
            chapter_ids.add(ch["id"])
        number = ch.get("number")
        if not _is_positive_int(number):
            errors.append(f"INVALID CHAPTER NUMBER at {where}: {number!r}")
        else:
            if number in chapter_numbers:
                errors.append(f"DUPLICATE CHAPTER NUMBER at {where}: {number} (already {chapter_numbers[number]})")
            else:
                chapter_numbers[number] = str(ch.get("id"))
            if _is_positive_int(spec_chapters) and number > spec_chapters:
                errors.append(f"CHAPTER NUMBER EXCEEDS SPEC: {ch.get('id')} is chapter {number}, spec has {spec_chapters}")
        status = ch.get("status")
        _check_status(status, f"{where}.status", errors, CHAPTER_STATUSES)
        for ref_field, valid, code in (
            ("character_ids", char_ids, "DANGLING CHARACTER"),
            ("location_ids", loc_ids, "DANGLING LOCATION"),
            ("object_ids", obj_ids, "DANGLING OBJECT"),
            ("foreshadowing_ids", fs_ids, "DANGLING FORESHADOWING"),
        ):
            refs = ch.get(ref_field, [])
            if refs is None:
                refs = []
            if not isinstance(refs, list):
                errors.append(f"{where}.{ref_field} must be a list")
                continue
            for ref in refs:
                if ref not in valid:
                    errors.append(f"{code}: {ch.get('id')} -> {ref}")
        target = ch.get("target_words")
        if _is_positive_int(target):
            planned_total += target
        else:
            errors.append(f"INVALID TARGET_WORDS at {where}: {target!r}")
        actual = ch.get("actual_words")
        if status in {"DONE", "REVISED"}:
            if not _is_positive_int(actual):
                errors.append(f"DONE CHAPTER MISSING ACTUAL WORDS: {ch.get('id')}")
            elif _is_positive_int(target):
                ratio = actual / target
                if ratio < 0.70 or ratio > 1.30:
                    errors.append(
                        f"WORD COUNT OUT OF RANGE: {ch.get('id')} actual={actual} target={target} "
                        f"({ratio:.0%}, allowed 70%–130%)"
                    )
        elif actual is not None and not _is_positive_int(actual):
            errors.append(f"INVALID ACTUAL_WORDS at {where}: {actual!r}")

    if len(chapters) > 0 and _is_positive_int(spec_chapters) and len(chapters) > spec_chapters:
        errors.append(f"TOO MANY CHAPTERS: project has {len(chapters)}, spec has {spec_chapters}")
    total_words = spec.get("total_words") if isinstance(spec, dict) else None
    if planned_total > 0 and _is_positive_int(total_words) and planned_total > total_words * 1.10:
        errors.append(
            f"OVER BUDGET: planned chapter targets sum to {planned_total}, exceeding 110% of total_words={total_words} "
            f"(limit {int(total_words * 1.10)})"
        )

    # Timeline
    timeline = project.get("timeline", [])
    if not isinstance(timeline, list):
        errors.append("TIMELINE must be a list")
        timeline = []
    tl_seen: set[str] = set()
    for i, item in enumerate(timeline):
        where = f"timeline[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{where} must be an object")
            continue
        if "id" in item:
            _check_id(item["id"], "TL", f"{where}.id", errors, tl_seen)
        chapter_ref = item.get("chapter")
        if chapter_ref is not None and chapter_ref not in chapter_ids:
            errors.append(f"DANGLING TIMELINE CHAPTER: {chapter_ref!r}")
        if "status" in item:
            _check_status(item.get("status"), f"{where}.status", errors)

    # History
    history = project.get("history", [])
    if not isinstance(history, list):
        errors.append("HISTORY must be a list")
        history = []
    history_seen: set[str] = set()
    for i, item in enumerate(history):
        where = f"history[{i}]"
        if not isinstance(item, dict):
            errors.append(f"{where} must be an object")
            continue
        if "id" in item:
            _check_id(item["id"], "CHG", f"{where}.id", errors, history_seen)
        if "status" in item:
            _check_status(item.get("status"), f"{where}.status", errors)

    # Misc types
    if not isinstance(project.get("output_selection"), dict):
        errors.append("OUTPUT_SELECTION must be an object")
    if not isinstance(project.get("handoff"), dict):
        errors.append("HANDOFF must be an object")

    return errors, warnings


def _load_project(target: Path) -> dict[str, Any]:
    path = target / "project.json"
    if not path.exists():
        raise FileNotFoundError(f"project.json not found in {target}")
    return json.loads(path.read_text(encoding="utf-8"))


def _format_errors(errors: list[str]) -> str:
    return "\n".join(f"  FAIL  {e}" for e in errors)


def cmd_validate(args: argparse.Namespace) -> int:
    target = Path(args.dir).expanduser()
    try:
        project = _load_project(target)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON in project.json: {exc}", file=sys.stderr)
        return 1
    errors, warnings = validate_project(project)
    for warning in warnings:
        print(f"  WARN  {warning}")
    if errors:
        print(f"INVALID: {len(errors)} error(s)")
        print(_format_errors(errors))
        return 1
    print(f"OK: {project.get('title')} ({target}) passed archive validation"
          + (f" with {len(warnings)} warning(s)" if warnings else ""))
    return 0


def _collect_status_items(project: dict[str, Any]) -> list[tuple[str, str]]:
    """Return (label, status) pairs for settings, characters, world and plot."""
    items: list[tuple[str, str]] = []
    spec = project.get("spec") or {}
    items.append(("故事规格", spec.get("status", "OPEN")))
    for s in project.get("settings") or []:
        if isinstance(s, dict):
            items.append((s.get("key") or s.get("id") or "设定", s.get("status", "OPEN")))
    for c in project.get("characters") or []:
        if isinstance(c, dict):
            items.append((f"{c.get('id', '?')} {c.get('name', '')}".strip(), c.get("status", "OPEN")))
    world = project.get("world") or {}
    for r in world.get("rules") or []:
        if isinstance(r, dict):
            items.append((f"{r.get('id', '?')} {r.get('name', '')}".strip(), r.get("status", "OPEN")))
    for loc in world.get("locations") or []:
        if isinstance(loc, dict):
            items.append((f"{loc.get('id', '?')} {loc.get('name', '')}".strip(), loc.get("status", "OPEN")))
    for obj in world.get("objects") or []:
        if isinstance(obj, dict):
            items.append((f"{obj.get('id', '?')} {obj.get('name', '')}".strip(), obj.get("status", "OPEN")))
    plot = project.get("plot") or {}
    if isinstance(plot, dict):
        items.append(("核心剧情", plot.get("status", "OPEN")))
    return items


def build_status_report(project: dict[str, Any]) -> str:
    lines: list[str] = []
    title = project.get("title", "未命名")
    slug = project.get("slug", "")
    stage = project.get("stage") or {}
    stage_current = stage.get("current", "?")
    stage_name = stage.get("name", "")
    completed = stage.get("completed") or []
    lines.append(f"# 续作简报｜{title}（{slug}）")
    lines.append(
        f"阶段：{stage_current}/12 {stage_name}｜已完成阶段：{', '.join(str(x) for x in completed) if completed else '无'}"
    )

    spec = project.get("spec") or {}
    lines.append(
        "规格：总字数 {total}｜章节数 {chapters}｜单章 {per}｜篇幅 {tier}｜视角 {pov}｜结构 {structure}｜受众 {audience}｜节奏 {pacing}".format(
            total=spec.get("total_words") if spec.get("total_words") is not None else "未定",
            chapters=spec.get("chapters") if spec.get("chapters") is not None else "未定",
            per=spec.get("chapter_words") if spec.get("chapter_words") is not None else "未定",
            tier=spec.get("length_tier") or "未定",
            pov=spec.get("pov") or "未定",
            structure=spec.get("structure") or "未定",
            audience=spec.get("audience") or "未定",
            pacing=spec.get("pacing") or "未定",
        )
    )

    items = _collect_status_items(project)
    counts = {code: 0 for code in STATUS_LABELS}
    for _, status in items:
        if status in counts:
            counts[status] += 1
    lines.append(
        "设定统计："
        + "｜".join(f"{label} {counts[code]}" for code, label in STATUS_LABELS.items() if counts[code])
    )

    chars = [c for c in project.get("characters") or [] if isinstance(c, dict)]
    if chars:
        lines.append(f"人物（{len(chars)}）：")
        for c in chars:
            role = c.get("role", "")
            status = STATUS_LABELS.get(c.get("status"), c.get("status", ""))
            identity = c.get("identity") or ""
            extra = f" — {identity}" if identity else ""
            lines.append(f"  - {c.get('id', '?')} {c.get('name', '')} [{role}/{status}]{extra}")
    else:
        lines.append("人物：尚无")

    chapters = [c for c in project.get("chapters") or [] if isinstance(c, dict)]
    done = [c for c in chapters if c.get("status") in {"DONE", "REVISED"}]
    spec_chapters = spec.get("chapters") or (len(chapters) if chapters else 0)
    lines.append(f"章节：已完成 {len(done)}/{spec_chapters if spec_chapters else '未定'}")
    pending = sorted(
        [c for c in chapters if c.get("status") in {"PLANNED", "DRAFT"}],
        key=lambda c: c.get("number", 0) if isinstance(c.get("number"), int) else 0,
    )
    if pending:
        nxt = pending[0]
        lines.append(
            f"下一章：{nxt.get('id')}《{nxt.get('title', '')}》[{nxt.get('status')}] 目标 {nxt.get('target_words', '?')} 字"
        )
    elif chapters:
        lines.append("下一章：全部章节已完成或已修")
    else:
        lines.append("下一章：尚无章节规划")

    open_fs = [
        f for f in project.get("foreshadowing") or []
        if isinstance(f, dict) and f.get("status") not in {"PAID_OFF", "ABANDONED"}
    ]
    if open_fs:
        lines.append(f"待回收伏笔（{len(open_fs)}）：")
        for f in open_fs:
            payoff = f.get("payoff_chapter")
            payoff_text = f"计划第 {payoff} 章回收" if payoff else "回收章未定"
            lines.append(f"  - {f.get('id', '?')} {f.get('label', '')} [{f.get('status', '?')}]，{payoff_text}")
    else:
        lines.append("待回收伏笔：无")

    pending_items = [(label, status) for label, status in items if status in {"OPEN", "PROVISIONAL"}]
    if pending_items:
        lines.append("待定/暂定项：")
        for label, status in pending_items:
            lines.append(f"  - {label}【{STATUS_LABELS.get(status, status)}】")
    else:
        lines.append("待定/暂定项：无")

    selection = project.get("output_selection") or {}
    selected = selection.get("selected") or []
    lines.append(
        "输出选择："
        + ("、".join(str(x) for x in selected) if selected else "未选择")
        + "｜模式：{}｜深度：{}｜语言：{}".format(
            selection.get("mode") or "未定",
            selection.get("depth") or "未定",
            selection.get("language") or "未定",
        )
    )
    handoff = project.get("handoff") or {}
    lines.append(f"上次交接：{handoff.get('next_action') or '无'}")
    if handoff.get("last_user_request"):
        lines.append(f"用户最后要求：{handoff.get('last_user_request')}")
    history = [h for h in project.get("history") or [] if isinstance(h, dict)]
    if history:
        last = history[-1]
        lines.append(f"最近变更：{last.get('id', '?')} {last.get('change', '')}（{STATUS_LABELS.get(last.get('status'), last.get('status'))}）")
    return "\n".join(lines)


def cmd_status(args: argparse.Namespace) -> int:
    target = Path(args.dir).expanduser()
    try:
        project = _load_project(target)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON in project.json: {exc}", file=sys.stderr)
        return 1
    errors, _warnings = validate_project(project)
    if errors:
        print(f"ERROR: archive has {len(errors)} validation error(s); fix before resuming:", file=sys.stderr)
        print(_format_errors(errors), file=sys.stderr)
        return 1
    print(build_status_report(project))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Story Creator Studio project archive helper")
    sub = parser.add_subparsers(dest="command", required=True)

    init_p = sub.add_parser("init", help="create a new story project archive")
    init_p.add_argument("dir", help="project directory, e.g. story-projects/echo-testimony")
    init_p.add_argument("--title", help="story title (default: directory name)")
    init_p.add_argument("--slug", help="project slug (default: directory name)")
    init_p.add_argument("--language", default="zh-CN", help="project language code")
    init_p.add_argument("--chapters", type=int, help="planned number of chapters")
    init_p.add_argument("--chapter-words", type=int, dest="chapter_words", help="target words per chapter")
    init_p.add_argument("--total-words", type=int, dest="total_words", help="planned total words")
    init_p.add_argument("--pov", choices=["first", "third-limited", "third-omniscient", "omniscient"], help="narrative POV")
    init_p.add_argument("--structure", help="story structure")
    init_p.add_argument("--audience", help="target audience")
    init_p.add_argument("--pacing", help="narrative pacing")
    init_p.set_defaults(func=cmd_init)

    status_p = sub.add_parser("status", help="print a resume brief")
    status_p.add_argument("dir")
    status_p.set_defaults(func=cmd_status)

    validate_p = sub.add_parser("validate", help="validate project.json")
    validate_p.add_argument("dir")
    validate_p.set_defaults(func=cmd_validate)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
