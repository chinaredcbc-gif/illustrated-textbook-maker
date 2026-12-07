# Asset Extraction 资产提取 (v3 新增 / v4 加可用版)

A textbook that teaches the idea but drops the source's actual prompts, code, settings and commands has dropped the most reusable part. Learners collect proven prompts — the verbatim asset IS the treasure. Extract assets, do not paraphrase them away.

## What counts as an asset

- A prompt shown or read out in the source (on screen, in a screenshot, in a document).
- A code snippet, command sequence, config or settings panel (values included).
- A parameter set: sizes, ratios, temperatures, step counts, model names — the numbers that make it work.

## How to extract — go back to the original file

1. Locate the asset in the source and note its position: video timestamp (e.g. 5:00) or document page/section.
2. Go back to the ORIGINAL file, not a compressed preview: extract the frame at that timestamp (ffmpeg -ss), crop and enlarge the region that carries the text, then read it.
3. Transcribe the asset text character by character. Where a character is genuinely unreadable, mark it with [?] inside the text and lower the confidence — never silently guess-fill.
4. If the asset is audio-only (read aloud, not shown), take it from the transcript (see source-handling transcript-first rule) and note the timestamp range.

## The asset card (spec field `assets[]`)

Every asset becomes a card with all seven fields — a card missing a field is not finished:

| Field | Meaning |
|---|---|
| `title` | What this asset is, in plain words |
| `timestamp` | Where it lives in the source: video timestamp / time range, or document page / section name |
| `confidence` | One of three grades, honest: 逐字 (read character-by-character from a clear original), 部分 (most of it read, some characters/parts unreadable or cut off — say which part in the text with [?]), 大意 (only the gist could be recovered; the text is a faithful paraphrase and must be labelled as such) |
| `text` | The full asset text (the archival version). For 逐字/部分 this is the original wording, line breaks kept. For 大意 this is the paraphrase, clearly the gist only. |
| `use` | One sentence: what the user uses this asset for |
| `change` | What may be changed when reusing it: which parameters/words are variable, and what must stay fixed |
| `usable` | ★ (v4) The usable version — see the next section. Mandatory for every card. |

## The usable version 可用版 (v4 新增)

The archival `text` is for keeping the source honest — it carries [被字幕遮挡] / [读不清] / [?] marks and the source's own names and values. The learner copies an asset to USE it, and an archival text forces them to clean it first. Every card therefore also carries a `usable` version they can paste as-is:

- Start from the archival text; remove every [被字幕遮挡] / [读不清] / [?] mark. Close a gap by reasonable bridging or by dropping the broken fragment — but never invent a key parameter (a number, a model name, a step) the original did not show. If a gap cannot be closed without inventing, keep the usable version shorter rather than fuller.
- Replace everything the user must personalise (names, faces, topics, file names, values from the source author's project) with a placeholder written as 【换成你的××】, e.g. 【换成你的发型】, 【换成你的主题】. Fixed parts stay word-for-word.
- The usable version must stand alone: pasted into the target tool exactly as rendered, it works. No footnote knowledge required.
- The renderer labels the block “可用版（直接粘贴）” and notes on the card that the usable version has been cleaned （可用版已清理标记） — the archival text above it keeps the marks, so honesty is preserved: the card shows both what the source really said and what to paste.
- Checker item 16 enforces this: every asset card in the appendix must contain a non-empty usable block.

## Placement and rules

- Asset cards render in the chapter's 资产附录 section (blueprint part 9, after the check, before 学完再看). Asset text is source content, NOT an outside link — the links-only-in-学完再看 rule does not apply to it.
- Never present a 大意 card as if it were verbatim. Confidence inflation is the worst failure of this layer.
- Never drop an asset because the chapter's main point is elsewhere. If the source shows a full prompt and the chapter teaches a neighbouring point, the prompt still goes into the appendix of that chapter (or of the lesson whose point it belongs to in book mode).
- Long assets (a full-page prompt, a long config): keep the full text in the card. The appendix may be long; the plain-explanation density limit does not apply to asset text.
- If a source truly contains no extractable asset, `assets` may be an empty list ONLY when the transcript/coverage note says so explicitly ("本章源材料未出现提示词/代码/设置类资产"). The checker item 14 will fail such a chapter by design — the agent must then state in the delivery message why there is no asset, instead of hiding the failure.
