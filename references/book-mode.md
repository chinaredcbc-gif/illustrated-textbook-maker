# Whole-Book Mode 整本拆书 (v2 新增)

When the source is a course, a link series, or a systematic route, do NOT make one long chapter. Make a book.

## Tree rule
- Three-level numbering only: X (chapter) → X.Y (section) → X.Y.Z (micro-lesson). No fourth level.
- One knowledge point per micro-lesson. If a lesson needs >4 short plain paragraphs, split it into two lessons.
- Lessons are ordered by dependency: a lesson may only use what earlier lessons taught.

## Book spec
Follow `templates/book-spec.example.json`:
- `title`, `learner`, `chapters[]` each with `id`, `title`, `lessons[]` each with `id`, `title`, `goal`, `is_project` (bool).
- Mark at least one follow-along project per chapter group for hands-on subjects (programming, implementation, deployment). A book of pure theory lessons for a hands-on subject fails review.

## Rendering
- One HTML per lesson via build_textbook.py, each carrying `book: {id, prev, next}` in its spec for prev/next navigation.
- One book index page listing the full tree with a check-off per lesson; check-offs must persist (localStorage in a single-file book, server state in a space).
- ★ (v4) Delivery follows `delivery-check.md`: the book the user receives is assembled into ONE self-contained HTML (lessons + appendices embedded, in-page anchors) and must pass `scripts/check_book.py` before delivery. The per-lesson HTML files are working files, not the delivery.
- Never deliver the tree alone as "the book". A tree with no taught lessons is a table of contents, not a textbook — this was the exact v1 failure mode: a tree delivered with no taught lessons.

## Coverage per book
- The index states total lessons planned vs actually written. Partial books are delivered as partial, named as such.
