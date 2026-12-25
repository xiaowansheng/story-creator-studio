# Story Creator Studio Skill Implementation Plan

> **For agentic workers:** Execute this plan task by task. Steps use `- [x]` tracking. This is a content package (Markdown + deterministic helper scripts), so verification uses structural validators, retrieval checks, and subagent acceptance runs.

**Goal:** Build the complete `story-creator-studio` skill package specified by the user: a flexible interactive story creation, screenwriting, visual/animation direction, and production-output system.

**Architecture:** `SKILL.md` is the always-loaded operating system: intake, five interaction modes, 12 non-linear stages, state rules, output gating, quality gate, and a one-level routing table. `references/` holds deep domain modules loaded on demand. `templates/` fixes output shapes. `examples/` demonstrates full workflows. `scripts/` provides deterministic archive initialization, archive validation, and package validation. `evals/` holds acceptance tests and outputs.

**Tech Stack:** Markdown + YAML frontmatter; Python 3 standard library only for scripts/tests.

**Spec:** User-provided "Story Creator Studio — 完整 Skill 设计方案" (in conversation). Binding requirements: five roles; five interaction modes (A–E); 12 flexible stages; state labels; 10+ continuity archives; modification-impact checks; separate novel/screenplay outputs; visual design, image prompts, video prompts, 2D/3D animation, character action, camera, VFX, storyboard, audio, post-production, tool adaptation; user-selected output menu; examples and acceptance tests; cross-session archive recovery.

## Global Constraints

- All required paths from the design must exist: `SKILL.md`; 21 named `references/*.md`; 13 named `templates/*.md`; 3 named `examples/*.md`. Extra `references/quality-control.md`, `scripts/`, `evals/` are allowed and expected.
- `SKILL.md` frontmatter: `name: story-creator-studio`, description ≤1024 chars, third person, trigger-focused, no workflow summary.
- `SKILL.md` must stay concise (target ≤350 lines) and reference every deep module one level deep.
- Status vocabulary is fixed: `已确认 / AI 推荐 / AI 代定 / 暂定 / 待定 / 已修改` (English codes `CONFIRMED / AI_SUGGESTED / AI_DECIDED / PROVISIONAL / OPEN / SUPERSEDED`).
- AI never silently overwrites confirmed settings; never auto-bundles unselected output modules; never requires completing every stage; never repeats answered questions.
- All scripts use Python standard library only and work from the repository root.
- Examples and templates use one consistent archive filename scheme and ID conventions (`CH-001`, `CHAR-001`, `LOC-001`, `OBJ-001`, `SHOT-001`, `FS-001`).
- Do not invent tool-specific parameters. Unknown tool capabilities must be labeled as needing verification.

## Review Focus

- User gives several facts plus "just decide": skill must start creating immediately, label only genuinely inferred items `AI 代定`, and not interrogate.
- User changes a confirmed core fact mid-project: skill must output an impact table, mark old values `已修改`, and update dependent archives rather than only editing one field.
- User asks for only one output family (e.g., novel chapter or animation prompt): no other output family leaks into the response.
- Resume from partial archive: skill must honor old facts (POV, props, foreshortening, word count) and not fabricate missing memory.
- Ambiguous/unknown target tool: skill must ask or provide tool-neutral prompt + verification note instead of inventing syntax/limits.

---

### Task 1: Plan, eval manifest, and baseline capture

**Files:** Create `docs/superpowers/plans/2026-12-26-story-creator-studio.md`, `evals/evals.json`, `docs/verification/baseline-notes.md`.

- [x] Draft acceptance eval manifest covering the 13 scenarios from the design.
- [x] Run 4 baseline subagent prompts (autonomy+output control, change impact, 3D shot prompt quality, archive resume) before any skill files exist.
- [x] Record baseline failure patterns verbatim in `docs/verification/baseline-notes.md`.

### Task 2: Package validation script and skeleton

**Files:** Create `scripts/validate_skill.py`, directories `references/`, `templates/`, `examples/`, `scripts/`, `evals/`.

- [x] `validate_skill.py` checks required files, frontmatter limits, required headings/phrases, link resolution for all `references/...` and `templates/...` mentions, size budgets, and eval manifest JSON.
- [x] Run it before content exists; confirm it fails listing missing files.

### Task 3: Main `SKILL.md`

**Files:** Create `SKILL.md`.

- [x] Frontmatter, five roles, 10 operating rules, fast intake table, five interaction modes, stage map, artifact/state model, chapter cycle, output menu, quality gate, routing table to all refs/templates/examples/scripts.
- [x] Verify line count and link table via validator.

### Task 4: Core story references

**Files:** Create `references/interaction-system.md`, `story-ideas.md`, `story-types.md`, `story-structure.md`, `character-design.md`, `world-building.md`, `plot-design.md`, `cinematic-writing.md`, `story-continuity.md`, `quality-control.md`.

- [x] Each module leads with contents/purpose, then operational procedures, tables, examples, and checklists; cross-module contracts use fixed IDs/status names.
- [x] `interaction-system.md` encodes modes A–E, option-card contract, AI autonomy/delegation, repair/rollback, ambiguity handling.
- [x] `story-continuity.md` defines the story archive layout, status schema, change-impact algorithm, chapter record protocol, resume protocol.
- [x] `quality-control.md` defines story + visual + audio/production checks and reporting format.

### Task 5: Visual and animation references

**Files:** Create `references/visual-design.md`, `image-prompt-guide.md`, `video-prompt-guide.md`, `animation-2d.md`, `animation-3d.md`, `character-animation.md`, `camera-movement.md`, `visual-effects.md`, `storyboard-guide.md`.

- [x] Visual bibles and prompt grammars produce consistent IDs, subject anchors, shot numbering, duration budgets, and continuity fields.
- [x] Animation modules specify pose/action structure, keyframes/rig logic, timing, and end-state handoff.
- [x] Camera/VFX/storyboard modules contain bilingual movement/effect vocabularies and executable prompt recipes.

### Task 6: Audio, post-production, tool adaptation references

**Files:** Create `references/audio-design.md`, `post-production.md`, `tool-adaptation.md`.

- [x] Audio includes voice/Dialogue/SFX/music prompt fields and sync method.
- [x] Post-production includes edit list, transitions, grade, subtitles, pipeline output.
- [x] Tool adaptation never invents capabilities; uses tool-profile table + verified/unknown clauses.

### Task 7: Templates

**Files:** Create all 13 `templates/*.md`.

- [x] Each template has front matter fields or a compact header, stable IDs, status tags, and fill rules.
- [x] Templates align field names with validators/examples/archive layout.

### Task 8: Worked examples

**Files:** Create `examples/fantasy-story-example.md`, `examples/mystery-story-example.md`, `examples/animation-production-example.md`.

- [x] Fantasy example shows interactive intake → archive → outline → chapter snippet → output selection → continuation.
- [x] Mystery example shows change-impact + continuity + screenplay/shot conversion.
- [x] Animation example shows story-to-3D animation pipeline: visual bible → shot list → bilingual prompts → audio/post.

### Task 9: Deterministic scripts

**Files:** Create `scripts/story_project.py` (init/validate/status), `scripts/validate_skill.py`; tests in `tests/test_scripts.py`.

- [x] `story_project.py` creates a cross-session project directory with archive files, validates required state/ID/status constraints, prints resume status.
- [x] Tests run with `python -m unittest discover -s tests -v` and cover init, validation failures (bad status, dangling character ref, chapter word-count mismatch, over-budget chapter plan), status output.

### Task 10: Structural verification + subagent acceptance runs

- [x] Run `python scripts/validate_skill.py`; all checks pass.
- [x] Run `python -m unittest discover -s tests -v`; all tests pass.
- [x] Run with-skill subagent acceptance tests for the 13 design scenarios (or grouped variants) into `evals/iteration-1/`; grade with scripted rubric + manual review.
- [x] Record failures, patch skill/references, rerun failing cases (iteration 2), and record final results in `docs/verification/acceptance-report.md`.

### Task 11: Final review and delivery package

- [x] Fresh-context reviewer checks spec coverage, contradictions, link integrity, output leakage risks.
- [x] Fix all Critical/Important findings; rerun validators/tests.
- [x] Produce `dist/story-creator-studio.skill` (zip with SKILL.md at archive root? verify layout) or documented tar/zip; final summary lists files, verification evidence, and any residual limitations.
