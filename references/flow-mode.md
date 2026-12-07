# Flow Mode 流程模式 (v4 新增)

The textbook teaches; the flow makes the user DO. When the source is a project tutorial, the user does not want 12 lessons of explanation — they want one page they can follow step by step until the project exists. In real use, a project-tutorial textbook was rejected for exactly this reason (“too many words, I don't know what to look at — I just want one foolproof flow that teaches me to build the project, step by step”). The step flow built from that same source is what the learner actually used.

## When flow mode applies

- Source is a project tutorial / follow-along / build-along (make a website, build an app, deploy a service, produce a video): **flow mode is the main delivery, by default.** Build the flow first; the textbook (if also made) is the reference appendix for looking up details.
- Source is principle/concept teaching (what is an Agent, how a protocol works): textbook mode, no flow needed.
- Mixed source: flow first, textbook lessons as the appendix it links to.
- Decide the mode at workflow step 0, before extracting anything. When in doubt for a hands-on source, choose flow.

## The flow spec

Follow `templates/flow-spec.example.json`. Fields:

- `title`: the outcome, plain (e.g. “照着做就行：做出同款个人网站”).
- `intro`: ONE sentence giving the whole route at a glance (先备料 → 再施工 → 最后交付 style). Rendered as the lead block.
- `steps[]`: each step is an object:
  - `n` (optional): step number; omit to auto-number in order.
  - `title`: short imperative title （备齐工具 / 把照片变成卡通形象）.
  - `do`: ONE sentence, ≤60 chars, saying exactly what to do in this step. No theory, no background — if it needs explaining, the explanation belongs in the textbook appendix, not here.
  - `prompt` (optional): a paste-ready block the user copies verbatim at this step (a prompt, a command, a sentence to say to an AI). Must be usable as-is — for assets taken from the source, use the asset's usable version (see `asset-extraction.md`), not the archival text with [?] marks.
  - `prompt_label` (optional): the caption over the prompt block （复制这段 / 第一句）.
  - `long_prompt` (optional): a long paste-ready text (hundreds/thousands of chars). Rendered folded inside a `<details>` element so the page stays scannable; the user opens it only at that step.
  - `note` (optional): at most ONE sentence — a pitfall or a key trick for this step only.
  - `done`: the completion standard — what the user can SEE or CHECK when this step is finished. Observable, not “理解了 X”.

## Ordering rule — one line, no back-references

- Steps run in a single line the user never has to jump around in: **先备料 (materials/tools first) → 再施工 (build in dependency order) → 最后交付 (publish/deliver last)**.
- A step may only use things produced by earlier steps. If step 7 needs a file, some earlier step must have created it and said its name.
- Total steps ≤ 15. More than that means the flow has not converged: demote detail steps into the textbook appendix and keep the flow to the spine. (check_flow.py item 5 enforces this.)

## Page behaviour

- Rendered by `scripts/build_flow.py` into ONE self-contained HTML file (see `delivery-check.md` — the single-file rule applies to flows too).
- Every step carries a checkbox; check-offs persist in localStorage so the user can stop and resume.
- Long prompts are folded (`<details>`); short prompts sit in a dark copy block. Nothing else on the page competes for attention: no diagrams, no confusion sections, no further-reading lists.

## Flow vs textbook — the relationship

- The flow is the main delivery for project sources; the textbook is its appendix. The flow page may link (by anchor, same file, or a named companion file stated in the delivery message) to the textbook for “想抠细节再翻它”.
- Never deliver ONLY the textbook for a project tutorial and call it done — that is the v3 failure this mode exists to fix.
- The textbook's coverage/transcript/asset rules still apply to the material the flow is built from: transcription first, assets extracted verbatim, and the flow's prompt blocks come from the assets' usable versions.
