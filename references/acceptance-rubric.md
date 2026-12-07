# Acceptance Rubric 验收表 (v4 — 16 items + 整本交付检查)

Run `scripts/check_textbook.py` first for the mechanical items, then judge the human items yourself. Before delivery, also run `scripts/check_book.py` on the final delivered file (see `delivery-check.md`) — a content-perfect chapter in a broken package still fails.

## Mechanical items, checked by script (16)

1. Knowledge diagram is inline SVG.
2. Diagram caption tells what to look at (≥10 chars).
3. Plain explanation section exists.
4. Plain explanation is not dense: ≤4 paragraphs and ≤1200 chars total (the anti-dizzy density rule).
5. Goal is one do-able sentence (本章一句话 present, ≤80 chars).
6. Worked example has at least 3 steps.
7. Practice section exists.
8. Practice has a runnable block (code/command) AND a stated expected result.
9. Practice has a variant exercise (变式).
10. Confusion section has at least 2 items.
11. Check section has a pass standard AND a reread pointer for failures.
12. Outside links only after 学完再看 AND a coverage note (本章覆盖) is present.
13. ★ Transcript note present (转录稿 block rendered from the spec `transcript` field: source method + file path, or a recorded failure reason / not-applicable reason).
14. ★ Asset appendix present with at least 1 asset card (id="assets", class="asset").
15. ★ Knowledge point carries a source position: a timestamps block (class="timestamps") is rendered, or the coverage note contains a timestamp (e.g. 0:15) / page reference.
16. ★ (v4) Every asset card carries a usable version: each card in the appendix contains a non-empty usable block (class="asset-usable") — marks cleaned, personal parts replaced with 【换成你的××】 placeholders, paste-ready as-is.

## Human items, judged by the agent

- A reader who skipped the source can finish the chapter, run the practice, and pass its check without opening any link.
- The diagram and the text use the same terms.
- The worked example and practice use the learner-profile context (the learner's own projects / real work).
- The confusion points are real mistakes, not invented filler.
- The practice variant genuinely cannot be passed by copying the example.
- The coverage note is honest — it matches what was actually fetched.
- ★ The transcript note is honest: a claimed transcript file really exists beside the output; a claimed failure really was attempted.
- ★ Asset confidence grades are honest: nothing graded 逐字 that was not read character-by-character from the original; every [?] gap is visible.
- ★ No asset shown in the source segment was dropped, and no knowledge point lacks a source position.
- ★ (v4) Usable versions are honest: gaps were bridged or dropped, never filled with invented key parameters; placeholders mark exactly the parts the user must personalise, and the fixed parts match the archival text.

## Scoring

- All 16 mechanical items pass and at least 7 of 10 human items pass, AND check_book.py passes on the delivered file: deliver.
- Any mechanical item fails: fix and recheck, do not deliver. Sole explained exception: item 14 when the source segment genuinely contains no extractable asset — the reason must be stated in the chapter notes AND the delivery message.
- 6 or fewer human items pass: rewrite the weak sections, do not patch with extra links.
- check_book.py fails on the delivered file: fix the package (embed into a single file, repair anchors), never deliver a FAIL.
