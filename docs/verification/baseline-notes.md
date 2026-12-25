# Baseline Observations (pre-skill RED phase)

Four baseline subagents answered representative user requests without any `story-creator-studio` skill installed. Raw responses are stored in `/tmp/opencode/story-creator-studio/baseline/run-*.md` during development.

## Run 1 — autonomy + output control + chapter delivery

- Raw size: 2,152 characters including title (target ~2,000, acceptable).
- Strengths: asks zero questions; only outputs prose; complete chapter with clear hook; strong premise and consistent world logic; respects "only novel body".
- Gaps to close in the skill:
  - No `AI 代定`/`暂定` ledger visible or saved, so future chapters cannot distinguish what the user authorized from what the agent invented.
  - No chapter receipt/handoff (word count, new facts, planted foreshadowing, next-chapter state), so continuity depends on the model remembering the prose.
  - The first response jumps straight into drafting even when the user's specification is thin; acceptable here because the user said "all up to you", but a reusable skill should show a half-page decisions summary or maintain an archive so later turns remain consistent.

## RED synthesis — what the skill must change

1. Every non-trivial project needs a lightweight state ledger with explicit status labels and IDs; prose-only users see at most a minimal receipt, not extra production modules.
2. Change requests need a structured impact table covering past chapters, relationships, world rules, foreshadowing, and authorization boundaries.
3. Prompt-engineering answers must avoid unverified tool assumptions and expose assumptions/unknown slots.
4. Chapter continuation must end with a state receipt and avoid restating old archive entries or inventing unrecorded prior events.
5. Strong baseline prose is not the gap; the gap is durable control of state, output scope, and production continuity across turns.

## Run 2 — protagonist identity change impact

- Raw size: 1,349 characters.
- Strengths: gives a direct replacement, preserves the old surface identity as a hidden truth, and lists real ripple effects (orphan/royal contradiction, empire in the apocalypse, pocket-watch setup, first-three-chapter review, villain motivation).
- Gaps to close in the skill:
  - No explicit state ledger (`已修改` / `已确认` / `待定`); new decisions are mixed with confirmed changes.
  - Does not separate "what is changed now" from "what needs user authorization" (e.g., villain link, reveal timing, rewriting chapters 1–3) in a single status table.
  - Offers an optional follow-up ("把正文贴给我") rather than a structured update packet for dependent archives (timeline, foreshadowing, chapter log, outline).
  - Does not warn that rewriting already-written chapters is a separate authorized action.

## Run 3 — 3D shot + bilingual prompt quality

- Raw size: 3,890 characters.
- Strengths: 5 shots sum exactly 15.0 s; strong visual anchors (silver hair, cyan clip, black rain jacket, amber chip); bilingual prompts and negatives; shot action includes start/mid/end; uses hard cuts cleanly.
- Gaps to close in the skill:
  - Adds unrequested production assumptions (16:9, 24fps) and a tool-limit workaround without labeling them as assumptions or checking the target tool.
  - Shot table does not use stable IDs (`SHOT-001`) or explicit start/end state + handoff fields per shot, which makes cross-session revision harder.
  - No archive/receipt of continuity anchors for later shots; reusing the shot later would require re-extracting facts from prose prompts.
  - Bilingual prompt is a full translation rather than a compact anchor block + per-shot prompt; efficient, but less reusable when only one shot changes.

## Run 4 — archive resume, chapter 4

- Raw size: 1,137 characters including title (target ~1,000, acceptable).
- Strengths: first-person; respects fear of water, left-brow scar, memory-extraction cost, blue bottle, mother's song; does not reveal villain or final twist; ends on a hook.
- Gaps to close in the skill:
  - No archive update receipt, so continuity state after the chapter is lost.
  - Adds a new location/prop ("监督处", "修复室反锁") without flagging them as provisional additions.
  - Output format is only prose + title; a minimal chapter receipt would prevent drift across sessions without restating old archive entries.
