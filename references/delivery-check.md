# Delivery Check 交付打包验收 (v4 新增)

A chapter can pass all 16 content items and still be undeliverable. v3's checks stopped at the single lesson; a real v3 delivery was a folder index whose links pointed at sibling files the learner did not have — tapping a lesson or the prompt-assets link did nothing. The content was fine; the package was broken. This layer checks the package.

## The delivery iron rules

1. **Single file by default.** What the user opens must be ONE self-contained HTML: lessons + appendices (assets, transcript) embedded in the same file, navigation by in-page anchors (`href="#..."`). If it cannot fit the single-file rule, say why in the delivery message — never silently ship a folder.
2. **Never deliver a page whose links point at sibling files** (relative `href`/`src` to other .html/.md files) as if it were the product. The user's viewer opens the one file alone; every relative link is a dead tap.
3. **Run `scripts/check_book.py` on the exact file being delivered, before delivery. A FAIL means do not deliver** — fix the package (embed, re-anchor, inline) and re-check. Report the check_book result (x/4) in the delivery message alongside the chapter checker result.
4. **Offline usable:** the delivered file makes zero external resource requests (no CDN scripts, stylesheets, fonts or images). It must open and work with no network.

## What check_book.py verifies (4 items)

1. Single-file self-contained: no `href`/`src` pointing at a local sibling file (any relative file reference fails and is listed).
2. Every in-page anchor `href="#x"` has a matching `id="x"` in the same file (missing targets are listed).
3. A check-off mechanism exists (checkbox inputs and/or localStorage persistence).
4. Zero external resource requests: no `http(s)` URL in any `<script src>`, `<link href>` or `<img src>`. (Ordinary `<a href>` reading links inside 学完再看 are content, not resource requests, and are allowed.)

## Assembling a single-file book

- Render each lesson as a `<section id="lesson-<id>">` inside one HTML; the index/tree links to `#lesson-<id>` anchors, never to files.
- Appendices (prompt assets, transcript) go in the same file as their own anchored sections.
- Check-offs: one checkbox per lesson/step, persisted with localStorage.
- Then run check_book.py; then deliver.

## Exception

Multi-file delivery is allowed only when the user explicitly asks for a folder/project structure (e.g. a code project). Then the delivery message must say it is a folder, name the entry file, and the agent must have verified the entry file's links resolve within that folder.
