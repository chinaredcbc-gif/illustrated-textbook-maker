# Chapter Template 章节模板 (v4)

Write a chapter spec JSON, then render it with `scripts/build_textbook.py`, then check it with `scripts/check_textbook.py` (16 items). For project-tutorial sources, write a flow spec instead (or as the main delivery) — see `references/flow-mode.md` and `templates/flow-spec.example.json`.

## Spec fields

- `title`: chapter title, plain and specific.
- `goal`: one sentence (≤80 chars) on what the user can DO after this chapter.
- `diagram`: object with `type` (flow, loop, contrast, topology, command-chain), `caption`, and `nodes`. For flow/loop/topology/command-chain, `nodes` is a list of short labels in order. For contrast, use `left_title`, `left_nodes`, `right_title`, `right_nodes`.
- `plain`: list of at most 4 short paragraphs (≤1200 chars total). First is the life analogy, second states its limit, the rest give the accurate wording and points needed for the check.
- `example`: object with `title`, `intro`, `steps` (each with `title`, `body`, optional `note`), and `summary`.
- `practice` (★ v2, mandatory): object with `run_title`, `code` (runnable code or real command sequence, no placeholders), `expected`, `variant` (变式练习, change one thing), `stuck_hint`. See `references/practice-layer.md`.
- `confusion`: list of at least 2 objects with `wrong`, `why`, `fix`.
- `coverage` (★ v2, mandatory): one sentence stating what of the source was read and what was not.
- `transcript` (★★ v3, mandatory): how the transcript was obtained — a string, or an object with `source` (method: existing subtitles / which transcription route / why not applicable), `file` (transcript file path beside the output, empty if none), `note` (or `failure_reason`: what was tried and where it got stuck, when transcription failed). See `references/source-handling.md`.
- `timestamps` (★★ v3, mandatory): list of strings giving the source position of this lesson's knowledge point — video timestamp/range (e.g. "0:15–0:45 模糊需求与开盲盒") or document page/section.
- `assets` (★★ v3, mandatory when the source shows any): list of asset cards, each with `title`, `timestamp` (source position), `confidence` (逐字 / 部分 / 大意), `text` (full original text; mark unreadable characters with [?]), `use` (one sentence), `change` (what may be changed on reuse), and `usable` (★ v4, mandatory: the paste-ready version — marks cleaned without inventing key parameters, personal parts as 【换成你的××】 placeholders). See `references/asset-extraction.md`.
- `check`: object with `task`, `pass_standard`, `reread`. Must test the same point as `practice`.
- `further`: list of objects with `title`, `url`, `adds`. The only place outside links may appear. (Asset text in `assets` is source content, not an outside link.)
- `sources`: list of strings naming where the teaching came from.
- `book` (optional, book mode): object with `id` (e.g. "2.1.1"), `prev`, `next` lesson titles for navigation.
- `learner` (optional): who this chapter is pitched for, per `references/learner-profile.md`.

See `templates/chapter-spec.example.json` for a complete filled v3 spec, and `templates/book-spec.example.json` for whole-book mode.
