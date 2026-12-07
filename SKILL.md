---
name: illustrated_textbook_maker
description: Turn any course, link, PDF, document or video transcript into a self-contained illustrated textbook — either a single chapter or a whole book with a three-level numbered tree — that teaches on the page with a diagram, plain-language explanation, one fully worked example, a hands-on practice layer (runnable code/commands + a variant exercise), confusion points and a check. Project-tutorial sources are delivered flow-first: a step-by-step foolproof flow page (do this, paste this, done when) is the main product and the textbook is its appendix. Video sources are transcribed first (timestamped transcript on file) and prompts/code/settings appearing in the source are extracted verbatim into an asset appendix, each asset with a paste-ready usable version. Deliveries are single-file and pass a whole-book package check. Activate when the user says make it into a textbook, teach this in the page, I do not understand this course, or gives learning material and wants it explained clearly in place instead of being sent to outside links.
argument-hint: "[source-or-topic]"
metadata:
  author: chen
  version: "4.0.0"
---

# 图文课本机 Illustrated Textbook Maker v4

Turn outside material into a textbook the user can finish learning — and finish doing — on the page, with the source's own assets kept verbatim.

v4 changes (2026-12-08, after a real project-tutorial textbook was rejected by its learner as “too many words — I can't find the point” and its folder-index delivery had dead links): ① dual mode — project tutorials are delivered flow-first (a foolproof step flow is the main product, the textbook its appendix), ② a whole-book delivery check (single file, anchors verified, check_book.py must pass before delivery), ③ every asset card gains a paste-ready usable version; checker 15 → 16 items. The v3 core (transcript-first, verbatim asset extraction, per-chapter checks) is unchanged.
v3 changes (2026-12-07, after a first real video run exposed both gaps): ① transcript-first is a hard rule for video (no silently substituting frames), ② a new asset-extraction layer (prompts/code/settings in the source are extracted verbatim into an appendix), ③ checker 12 → 15 items.
v2 changes (2026-12-07): ① single chapter → whole-book mode, ② reading → hands-on practice layer, ③ checker 7 → 12 items, ④ weak fetch → strong source handling with honest coverage, ⑤ generic → learner-profile aware.

## When to use

- Use when the user gives a course, link, PDF, screenshot, document or video transcript and wants to learn it.
- Use when the user says the material is confusing, too scattered, too thin, or only jumps to outside sites.
- Use when building a learning library, study notes, a chapter, or a whole systematic book for a course the user is following.
- Do not use for a one line factual answer, a news summary, or a document the user only wants filed.

## Iron rules (v1 kept, v2/v3 added marked ★)

- Teach every knowledge point on the page. Never deliver a chapter that is only titles plus outbound links.
- Put outside links only in the last section, named 学完再看, after the teaching is complete. (Asset text in the 资产附录 is source content, not an outside link.)
- Give every chapter exactly one main knowledge diagram that teaches the mechanism, not a decoration.
- Explain in plain language first with a life analogy, then give the accurate wording the user can repeat.
- Walk one complete example from start to finish in every chapter. Never list example titles without working them.
- Name 2 to 3 places where learners most easily get confused, and say why each confusion happens.
- End every chapter with a check the user can pass or fail in under 3 minutes, plus the pass standard in plain words.
- ★ One knowledge point per chapter/lesson. If a source point needs more than ~4 short plain paragraphs, split it — dense long pages overwhelm the learner (standing rule).
- ★ Every chapter MUST have a practice layer: one runnable code block or real command sequence the user can copy and run, plus one variant exercise that changes a number/parameter/name so the user cannot pass by copying. No practice layer = not a textbook, it is reading material.
- ★ Honest coverage: state in the chapter (coverage field) what part of the source was actually read and what was NOT covered. Never claim a whole course from a table of contents, a snippet, or frames alone.
- ★ Learner-profile aware: before writing, read `references/learner-profile.md` and adapt level, analogy domain and example context to the learner (e.g. beginner-friendly, analogies drawn from the learner's own domain — video-creation analogies for a video maker, real field-work analogies for a field engineer — in the learner's language, minimal/dizzy-proof layout).
- ★★ (v3) Transcript first for video: before writing any chapter from a video, produce a timestamped transcript — use an existing subtitle/transcript if one exists, otherwise actually transcribe. Save the transcript file beside the textbook and record it in the spec `transcript` field. Frame/shot analysis is allowed ONLY when transcription genuinely failed, and the failure (what was tried, where it got stuck) must be recorded in `transcript` and repeated in the delivery message. Never silently substitute frames for a transcript.
- ★★ (v3) Extract assets verbatim: every prompt, code snippet, command or settings set that appears in the source must be extracted by going back to the original file (frame extraction / crop-and-enlarge / page read) and kept as an asset card (full text, source timestamp or page, confidence 逐字/部分/大意， use, what may be changed), following `references/asset-extraction.md`. Paraphrasing a prompt away, or dropping it because it is not the chapter's main point, is a failure.
- ★★ (v3) Cite the source position for every knowledge point: each lesson records where its point comes from (video timestamp/range or document page/section) in the spec `timestamps` field, rendered on the page. A point with no source position is an invented point until proven otherwise.
- ★★★ (v4) Flow first for project tutorials: if the source teaches building/making something step by step, the main delivery is a flow page (numbered steps: one-sentence do + paste-ready prompt + observable done standard, ≤15 steps), and the textbook is its reference appendix. Delivering only the textbook for a project tutorial is a failure — see `references/flow-mode.md`.
- ★★★ (v4) Single-file delivery, package-checked: what the user opens is one self-contained HTML (content + appendices embedded, in-page anchors, zero external requests). Run `scripts/check_book.py` on the delivered file before delivery; a FAIL means do not deliver. Never hand over a page whose links point at sibling files the user does not have — see `references/delivery-check.md`.
- ★★★ (v4) Every asset card carries a usable version: beside the archival verbatim text (marks and confidence kept), a paste-ready version with all [被字幕遮挡]/[?] marks cleaned (without inventing key parameters) and personal parts replaced by 【换成你的××】 placeholders. Archival-only cards fail checker item 16.

## Three modes (decide at step 0)

### ★ Flow mode (v4, default main delivery for project tutorials)
Source is a project tutorial / follow-along → follow `references/flow-mode.md`: extract the procedure as numbered steps (title / do ≤60 chars / optional paste-ready prompt, long prompts folded / optional one-sentence note / done standard), render with `scripts/build_flow.py`, check with `scripts/check_flow.py` (6 items). Textbook lessons for the same source, when made, are the appendix the flow points to for details.

### Single-chapter mode (v1 behaviour, kept)

### Single-chapter mode (v1 behaviour, kept)
One source point / one short material → one chapter spec JSON → one HTML. Follow `references/chapter-blueprint.md` (now 10 parts).

### ★ Whole-book mode (v2, default for a course / a link series / a systematic route)
Follow `references/book-mode.md`:
1. Extract ALL points, order them by dependency, and build a three-level numbered tree (X → X.Y → X.Y.Z), one point per micro-lesson.
2. Write a book spec (`templates/book-spec.example.json`): title, tree, per-lesson goal, and which lessons have follow-along projects.
3. Render each lesson as a chapter (10 parts incl. practice and asset appendix), with prev/next navigation and a persistent check-off in the book index.
4. Mark follow-along project lessons explicitly — implementation/programming books must have a project every chapter group, not only theory.
A route outline without taught lessons is NOT a book. Do not deliver a tree alone.

## Workflow

0. ★ (v4) Decide the mode FIRST: project tutorial / follow-along source → flow mode is the main delivery (textbook as appendix); principle/concept source → textbook mode (single chapter or whole book). Record the decision; it shapes everything below.
1. Read the learner profile in `references/learner-profile.md`; note level, analogy domain, and density limit for this user.
2. Read the source handling rules in `references/source-handling.md` (v3 transcript-first) and obtain the source. ★ For video: get or make the timestamped transcript FIRST (step 2a) before extracting any points.
   - 2a. Transcript: find existing subtitles/transcript; if none, transcribe with an available route. Save the transcript file beside the output and fill the spec `transcript` field (source method + file path, or the recorded failure reason if transcription genuinely failed).
3. Extract the knowledge points from the transcript/text, their order, and what each point depends on. Record each point's source position (timestamp/page) for the spec `timestamps` field. Record coverage honestly; if fetch is partial, say so in the spec before writing.
4. ★ Extract assets following `references/asset-extraction.md`: go back to the original file for every prompt/code/settings set, extract verbatim, grade confidence honestly, and fill the spec `assets` list.
5. Refine the step-0 decision: single chapter or whole book (for a course/series/systematic request, book mode is mandatory); in flow mode, order the procedure 备料 → 施工 → 交付 and converge it to ≤15 steps.
6. Order points from what the user already knows to what is new, one point per chapter section, and write the spec JSON following `templates/chapter-spec.example.json` (v4 fields: `practice`, `coverage`, `book`, `transcript`, `assets` incl. `usable`, `timestamps`). In flow mode, write the flow spec following `templates/flow-spec.example.json`, taking each step's prompt from the assets' usable versions.
7. Choose the diagram type from `references/diagram-playbook.md` (v2 adds topology and command-chain) and describe it in the spec as nodes and arrows.
8. Write the plain explanation by `references/plain-language-rules.md`.
9. Write the worked example by `references/worked-example-rules.md`.
10. Write the practice layer by `references/practice-layer.md`: runnable block first, variant exercise second, expected result stated so the user can self-judge.
11. Write confusion points and the check by `references/chapter-blueprint.md`. The check must test the SAME point the practice exercised.
12. Render with `scripts/build_textbook.py` to a single self-contained HTML file. (Flow mode: render with `scripts/build_flow.py`.)
13. Run `scripts/check_textbook.py` (v4, 16 items) and fix every failed item before delivery. A chapter that fails the check is not done. (Sole exception: item 14 for a source with genuinely no extractable asset — then the delivery message must state that reason explicitly, per asset-extraction.md.) Flow pages: run `scripts/check_flow.py` (6 items) instead.
14. ★ (v4) Assemble the delivery as ONE self-contained HTML per `references/delivery-check.md` (lessons + appendices embedded, in-page anchors) and run `scripts/check_book.py` on that exact file. FAIL = do not deliver; fix the package and re-check.

## Output shape

- Flow mode (project tutorials): ONE flow HTML (numbered steps with check-offs) as the main delivery; textbook lessons, if built, are delivered as its appendix in the same single-file package.
- Single chapter: one HTML file the user can open directly, plus its spec JSON beside it — and, for video sources, the transcript file beside them.
- Whole book: delivered as ONE self-contained book HTML (three-level tree + check-offs + all lessons and appendices embedded with in-page anchors, per `delivery-check.md`); per-lesson HTML files are working files, not the delivery.
- Present the result by naming what was taught (or, in flow mode, what the user can now build by following it), what diagram was used, what the practice asks the user to run/change, which assets were extracted (and their confidence, and that usable versions are included), how the transcript was obtained (or why it failed), what part of the source was not covered, the checker result (x/16; flow pages x/6), and the delivery check result (check_book x/4).

## References

| Topic | File |
|---|---|
| Chapter blueprint (v3, 10 parts; v4 asset card) | `references/chapter-blueprint.md` |
| ★ Whole-book mode | `references/book-mode.md` |
| ★★★ Flow mode (v4) | `references/flow-mode.md` |
| ★★★ Delivery check (v4) | `references/delivery-check.md` |
| ★ Practice layer | `references/practice-layer.md` |
| ★★ Asset extraction (v3; v4 usable version) | `references/asset-extraction.md` |
| ★ Learner profile | `references/learner-profile.md` |
| Diagram playbook (v2) | `references/diagram-playbook.md` |
| Plain language rules | `references/plain-language-rules.md` |
| Worked example rules | `references/worked-example-rules.md` |
| Source handling (v3 transcript-first) | `references/source-handling.md` |
| Acceptance rubric (v4, 16 items) | `references/acceptance-rubric.md` |

## Scripts

| Script | Purpose |
|---|---|
| `scripts/build_textbook.py` | v4: render a chapter spec JSON (with practice/coverage/book/transcript/assets incl. usable/timestamps fields) into a self-contained illustrated HTML chapter |
| `scripts/check_textbook.py` | v4: check a rendered chapter for 16 required items and fail it if any part is missing |
| `scripts/build_flow.py` | ★ v4: render a flow spec JSON into a single-file step-flow page (checkboxes + localStorage, long prompts folded) |
| `scripts/check_flow.py` | ★ v4: check a rendered flow page for 6 items (do ≤60 chars, done present, prompts non-empty, numbering continuous, ≤15 steps, intro present) |
| `scripts/check_book.py` | ★ v4: check a whole delivery file for 4 package items (single-file self-contained, anchors resolve, check-off mechanism, zero external resource requests) — FAIL blocks delivery |

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
