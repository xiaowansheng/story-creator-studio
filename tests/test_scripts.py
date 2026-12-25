#!/usr/bin/env python3
"""Tests for Story Creator Studio helper scripts and package integrity."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORY_SCRIPT = ROOT / "scripts" / "story_project.py"
VALIDATE_SCRIPT = ROOT / "scripts" / "validate_skill.py"


def run_cli(script: Path, *args: object) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *[str(a) for a in args]],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def init_project(target: Path, *extra: object) -> subprocess.CompletedProcess[str]:
    return run_cli(
        STORY_SCRIPT,
        "init",
        target,
        "--title",
        "雾港钟声",
        "--slug",
        "mist-harbor",
        *extra,
    )


def read_json(target: Path) -> dict:
    return json.loads((target / "project.json").read_text(encoding="utf-8"))


def write_json(target: Path, data: dict) -> None:
    (target / "project.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def add_character(data: dict, char_id: str = "CHAR-001", name: str = "沈雾") -> None:
    data["characters"].append(
        {
            "id": char_id,
            "name": name,
            "role": "protagonist",
            "status": "CONFIRMED",
            "identity": "档案员",
            "visual_anchor": "左眉旧疤、藏青围巾",
        }
    )


def make_chapter(
    number: int,
    *,
    status: str = "PLANNED",
    target_words: int = 1000,
    actual_words: int | None = None,
    character_ids: list[str] | None = None,
) -> dict:
    return {
        "id": f"CH-{number:03d}",
        "number": number,
        "title": f"第{number}章",
        "status": status,
        "target_words": target_words,
        "actual_words": actual_words,
        "pov": "first",
        "summary": "",
        "character_ids": character_ids if character_ids is not None else ["CHAR-001"],
        "location_ids": [],
        "object_ids": [],
        "foreshadowing_ids": [],
        "ending_hook": "",
        "record": "",
        "file": f"chapters/CH-{number:03d}.md",
    }


class StoryProjectTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name) / "mist-harbor"

    def test_init_creates_archive_and_passes_validation(self) -> None:
        result = init_project(
            self.dir,
            "--chapters", 12,
            "--chapter-words", 1200,
            "--total-words", 14400,
            "--pov", "first",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        for rel in (
            "project.json",
            "story-profile.md",
            "character-bible.md",
            "world-bible.md",
            "relationship-map.md",
            "location-bible.md",
            "object-bible.md",
            "plot-bible.md",
            "foreshadowing.md",
            "timeline.md",
            "chapter-log.md",
            "chapters",
            "outputs",
        ):
            self.assertTrue((self.dir / rel).exists(), rel)
        data = read_json(self.dir)
        self.assertEqual(data["title"], "雾港钟声")
        self.assertEqual(data["spec"]["chapters"], 12)
        self.assertEqual(data["spec"]["chapter_words"], 1200)
        self.assertEqual(data["spec"]["total_words"], 14400)
        self.assertEqual(data["spec"]["status"], "CONFIRMED")
        check = run_cli(STORY_SCRIPT, "validate", self.dir)
        self.assertEqual(check.returncode, 0, check.stdout + check.stderr)
        self.assertIn("passed archive validation", check.stdout)

    def test_init_refuses_to_overwrite_existing_project(self) -> None:
        self.assertEqual(init_project(self.dir).returncode, 0)
        second = init_project(self.dir)
        self.assertNotEqual(second.returncode, 0)
        self.assertIn("already initialized", second.stderr)

    def test_invalid_status_is_rejected(self) -> None:
        self.assertEqual(init_project(self.dir, "--chapters", 5, "--chapter-words", 1000, "--total-words", 5000).returncode, 0)
        data = read_json(self.dir)
        data["spec"]["status"] = "DONE"
        write_json(self.dir, data)
        check = run_cli(STORY_SCRIPT, "validate", self.dir)
        self.assertEqual(check.returncode, 1)
        self.assertIn("INVALID STATUS", check.stdout)
        self.assertIn("spec.status", check.stdout)

    def test_dangling_character_reference_is_rejected(self) -> None:
        self.assertEqual(init_project(self.dir, "--chapters", 1, "--chapter-words", 1000, "--total-words", 1000).returncode, 0)
        data = read_json(self.dir)
        add_character(data)
        data["chapters"].append(make_chapter(1, character_ids=["CHAR-999"]))
        write_json(self.dir, data)
        check = run_cli(STORY_SCRIPT, "validate", self.dir)
        self.assertEqual(check.returncode, 1)
        self.assertIn("DANGLING CHARACTER: CH-001 -> CHAR-999", check.stdout)

    def test_done_chapter_word_count_must_be_in_range(self) -> None:
        self.assertEqual(init_project(self.dir, "--chapters", 2, "--chapter-words", 1000, "--total-words", 2000).returncode, 0)
        data = read_json(self.dir)
        add_character(data)
        data["chapters"].append(make_chapter(1, status="DONE", target_words=1000, actual_words=400))
        write_json(self.dir, data)
        bad = run_cli(STORY_SCRIPT, "validate", self.dir)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("WORD COUNT OUT OF RANGE", bad.stdout)

        data["chapters"][0]["actual_words"] = 960
        write_json(self.dir, data)
        good = run_cli(STORY_SCRIPT, "validate", self.dir)
        self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
        self.assertIn("passed archive validation", good.stdout)

    def test_planned_chapters_cannot_exceed_budget(self) -> None:
        self.assertEqual(init_project(self.dir, "--chapters", 2, "--chapter-words", 1000, "--total-words", 2000).returncode, 0)
        data = read_json(self.dir)
        add_character(data)
        data["chapters"] = [
            make_chapter(1, target_words=1500),
            make_chapter(2, target_words=1500),
        ]
        write_json(self.dir, data)
        over = run_cli(STORY_SCRIPT, "validate", self.dir)
        self.assertEqual(over.returncode, 1)
        self.assertIn("OVER BUDGET", over.stdout)

        data["chapters"][0]["target_words"] = 1000
        data["chapters"][1]["target_words"] = 1000
        write_json(self.dir, data)
        good = run_cli(STORY_SCRIPT, "validate", self.dir)
        self.assertEqual(good.returncode, 0, good.stdout + good.stderr)

    def test_spec_word_math_mismatch_is_reported_as_warning(self) -> None:
        self.assertEqual(init_project(self.dir, "--chapters", 10, "--chapter-words", 3000, "--total-words", 10000).returncode, 0)
        check = run_cli(STORY_SCRIPT, "validate", self.dir)
        self.assertEqual(check.returncode, 0, check.stdout + check.stderr)
        self.assertIn("SPEC WORD MATH", check.stdout)
        self.assertIn("WARN", check.stdout)

    def test_status_reports_resume_brief(self) -> None:
        self.assertEqual(init_project(self.dir, "--chapters", 12, "--chapter-words", 1200, "--total-words", 14400, "--pov", "first").returncode, 0)
        data = read_json(self.dir)
        add_character(data, "CHAR-001", "沈雾")
        add_character(data, "CHAR-002", "沈伯年")
        data["characters"][1]["role"] = "antagonist"
        data["chapters"] = [
            make_chapter(1, status="DONE", target_words=1200, actual_words=1210),
            make_chapter(2, status="PLANNED", target_words=1200),
        ]
        data["foreshadowing"] = [
            {
                "id": "FS-001",
                "label": "怀表停在 3:17",
                "purpose": "结局反转",
                "planted_chapter": 2,
                "reinforced_chapters": [5],
                "payoff_chapter": 9,
                "status": "PLANTED",
                "clues": ["停表时间", "养父左撇子"],
            }
        ]
        data["foreshadowing"][0]["status"] = "PLANTED"
        data["handoff"]["next_action"] = "继续写 CH-002，结尾揭开内鬼身份"
        data["handoff"]["last_user_request"] = "继续"
        write_json(self.dir, data)

        status = run_cli(STORY_SCRIPT, "status", self.dir)
        self.assertEqual(status.returncode, 0, status.stdout + status.stderr)
        out = status.stdout
        self.assertIn("# 续作简报｜雾港钟声", out)
        self.assertIn("已完成 1/12", out)
        self.assertIn("下一章：CH-002", out)
        self.assertIn("FS-001 怀表停在 3:17", out)
        self.assertIn("继续写 CH-002，结尾揭开内鬼身份", out)
        self.assertIn("CHAR-001 沈雾", out)

    def test_status_refuses_invalid_archive(self) -> None:
        self.assertEqual(init_project(self.dir).returncode, 0)
        data = read_json(self.dir)
        data["plot"]["status"] = "MAYBE"
        write_json(self.dir, data)
        status = run_cli(STORY_SCRIPT, "status", self.dir)
        self.assertEqual(status.returncode, 1)
        self.assertIn("INVALID STATUS", status.stderr)

    def test_status_tolerates_numeric_completed_stages(self) -> None:
        self.assertEqual(init_project(self.dir).returncode, 0)
        data = read_json(self.dir)
        data["stage"]["current"] = 3
        data["stage"]["name"] = "故事规格与结构"
        data["stage"]["completed"] = [1, 2]
        write_json(self.dir, data)
        status = run_cli(STORY_SCRIPT, "status", self.dir)
        self.assertEqual(status.returncode, 0, status.stdout + status.stderr)
        self.assertIn("已完成阶段：1, 2", status.stdout)

    def test_timeline_and_relationship_references_are_checked(self) -> None:
        self.assertEqual(init_project(self.dir, "--chapters", 1, "--chapter-words", 1000, "--total-words", 1000).returncode, 0)
        data = read_json(self.dir)
        add_character(data)
        data["relationships"].append(
            {"from": "CHAR-001", "to": "CHAR-002", "surface": "养父子", "status": "CONFIRMED"}
        )
        data["timeline"].append(
            {"id": "TL-001", "chapter": "CH-009", "story_time": "夜", "event": "未知章节", "status": "CONFIRMED"}
        )
        write_json(self.dir, data)
        check = run_cli(STORY_SCRIPT, "validate", self.dir)
        self.assertEqual(check.returncode, 1)
        self.assertIn("DANGLING RELATIONSHIP: to 'CHAR-002'", check.stdout)
        self.assertIn("DANGLING TIMELINE CHAPTER: 'CH-009'", check.stdout)


class ContentCoverageTests(unittest.TestCase):
    """Pins the required vocabulary from the design spec to its owning reference."""

    def assert_terms(self, rel_path: str, terms: list[str]) -> None:
        text = (ROOT / rel_path).read_text(encoding="utf-8")
        missing = [term for term in terms if term not in text]
        self.assertEqual(missing, [], f"{rel_path} missing required terms: {missing}")

    def test_camera_movement_covers_twelve_core_moves(self) -> None:
        self.assert_terms(
            "references/camera-movement.md",
            [
                "推镜头", "拉镜头", "横向摇镜", "纵向摇镜", "跟踪镜头", "环绕镜头",
                "升降镜头", "航拍镜头", "手持镜头", "第一人称视角", "慢动作", "延时摄影",
            ],
        )

    def test_visual_effects_covers_thirteen_effect_families(self) -> None:
        self.assert_terms(
            "references/visual-effects.md",
            [
                "火焰", "烟雾", "闪电", "水流", "爆炸", "粒子", "魔法阵", "能量波",
                "光束", "冰霜", "碎裂", "空间扭曲", "天气效果",
            ],
        )

    def test_character_animation_covers_standard_action_library(self) -> None:
        self.assert_terms(
            "references/character-animation.md",
            [
                "站立", "行走", "奔跑", "转身", "哭泣", "愤怒", "微笑", "恐惧",
                "攻击", "闪避", "防御", "跳跃", "握手", "拥抱", "拿取", "推门",
                "飞行", "瞬移", "变身", "施法",
            ],
        )

    def test_story_structure_covers_spec_options_and_structures(self) -> None:
        self.assert_terms(
            "references/story-structure.md",
            [
                "3000", "5000", "10000", "20000", "50000", "第一人称", "第三人称", "全知视角",
                "单线", "多线", "倒叙", "非线性", "儿童", "青少年", "成人", "全年龄",
                "快节奏", "均衡", "慢节奏", "逐步递进", "三幕式", "英雄之旅", "悬疑解谜式",
                "群像叙事", "单元剧", "连续剧",
            ],
        )

    def test_story_types_covers_ten_genres(self) -> None:
        self.assert_terms(
            "references/story-types.md",
            [
                "奇幻玄幻", "科幻", "悬疑", "恐怖", "历史", "爱情", "冒险", "现实", "末日", "动作",
                "修仙", "魔法", "异世界", "神话", "东方玄幻", "人工智能", "未来科技", "太空",
                "时间旅行", "犯罪", "侦探", "心理", "密室", "反转", "灵异", "怪谈", "克苏鲁",
                "心理恐怖", "宫廷", "战争", "灾难", "生存", "病毒", "文明崩塌", "特工", "武侠", "超级英雄",
            ],
        )

    def test_visual_and_prompt_references_cover_required_fields(self) -> None:
        self.assert_terms(
            "references/visual-design.md",
            ["标准形象", "正面", "侧面", "背面", "表情表", "场景视觉设计", "道具视觉设计", "色彩脚本"],
        )
        self.assert_terms(
            "references/image-prompt-guide.md",
            ["主体", "外貌", "动作/姿态/表情", "环境", "构图", "镜头/视角", "光线", "色彩", "风格/媒介", "负面提示词", "参考图"],
        )
        self.assert_terms(
            "references/video-prompt-guide.md",
            ["视频主体", "人物外观", "人物动作", "环境动态", "镜头运动", "景别", "运镜速度", "光线变化", "氛围", "镜头时长", "起始状态", "结束状态", "视觉风格"],
        )

    def test_animation_audio_post_and_tool_references_cover_required_fields(self) -> None:
        self.assert_terms(
            "references/animation-2d.md",
            ["关键帧", "中间帧", "表情", "口型", "行走", "奔跑", "跳跃", "战斗", "循环", "背景动态"],
        )
        self.assert_terms(
            "references/animation-3d.md",
            ["绑定", "骨骼", "面部", "物理", "布料", "头发", "镜头", "物体交互", "环境模拟"],
        )
        self.assert_terms(
            "references/audio-design.md",
            ["旁白", "对白", "声线", "情绪", "背景音乐", "环境声", "动作音效", "场景声", "声画同步表"],
        )
        self.assert_terms(
            "references/post-production.md",
            ["剪辑清单", "转场", "调色", "字幕", "声画", "合成", "输出清单"],
        )
        self.assert_terms(
            "references/tool-adaptation.md",
            ["工具档案", "不编造", "工具中立", "需核对", "槽位"],
        )

    def test_skill_main_file_encodes_core_operating_rules(self) -> None:
        self.assert_terms(
            "SKILL.md",
            [
                "用户控制方向", "不重复询问", "推荐不等于确认", "跳过不中断",
                "正式创作前有确认门", "输出不捆绑", "修改必查影响", "连续性优先",
                "不编造工具能力", "诚实记忆", "阶段 11 确认门", "章节字数算术",
                "故事档案", "跨会话恢复", "输出菜单", "交付硬规则", "路由表",
            ],
        )


class PackageIntegrityTests(unittest.TestCase):
    def test_skill_package_passes_structural_validation(self) -> None:
        result = run_cli(VALIDATE_SCRIPT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK: skill package passed structural validation", result.stdout)
        self.assertIn("references 22/22", result.stdout)
        self.assertIn("templates 13/13", result.stdout)
        self.assertIn("examples 3/3", result.stdout)

    def test_eval_manifest_has_sixteen_unique_acceptance_cases(self) -> None:
        data = json.loads((ROOT / "evals" / "evals.json").read_text(encoding="utf-8"))
        self.assertEqual(data["skill_name"], "story-creator-studio")
        self.assertEqual(len(data["evals"]), 16)
        self.assertEqual(len({e["id"] for e in data["evals"]}), 16)


if __name__ == "__main__":
    unittest.main()
