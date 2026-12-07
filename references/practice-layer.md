# Practice Layer 练习层 (v2 新增)

Reading is not learning for hands-on topics. Every chapter must let the user DO the point.

## Required parts (spec field `practice`)
1. `run_title` — what they will run.
2. `code` — one runnable block: real code (Python etc.) or a real command sequence (Linux/Docker/SQL). It must run/copy as-is, with no placeholder like `your_code_here`. Keep it ≤ ~20 lines.
3. `expected` — the exact expected result/output, in plain words, so the user can self-judge without asking.
4. `variant` — one variant exercise (变式练习): change ONE thing — a number, a parameter, a name, a condition — and predict/run again. The variant must be impossible to pass by copy-pasting the worked example unchanged.
5. `stuck_hint` — where to look if it fails (which earlier section, which common error).

## Rules
- The practice must exercise the SAME point as the chapter's check. Practice on A, check on B = fail.
- For non-code topics (concepts, video techniques): `code` becomes a concrete do-it sequence — exact steps/settings/timestamps to reproduce — still with expected result and a variant (change one setting and compare).
- State time: practice should take 5–10 minutes. Longer = it is a project lesson; mark it `is_project` in book mode instead.
- Never list exercise titles without the runnable block and expected result.
