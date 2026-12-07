#!/usr/bin/env python3
"""Check a rendered flow page (v4 flow mode) for the 6 required items.

Usage: check_flow.py <flow.html>
Prints one PASS or FAIL line per item and exits 1 if any item fails.
Items: 1 every step has a do sentence of <=60 chars; 2 every step has a
done (completion standard); 3 every rendered prompt block is non-empty;
4 step numbers are continuous from 1; 5 total steps <= 15 (a longer flow
has not converged — demote detail to the textbook appendix); 6 a one-line
intro overview exists.
"""
import re
import sys


def strip_tags(x):
    return re.sub(r"<[^>]+>", "", x).strip()


def main():
    if len(sys.argv) != 2:
        print("usage: check_flow.py <flow.html>")
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        text = fh.read()
    results = []

    step_blocks = re.findall(r'<section class="fstep" data-n="(\d+)"[^>]*>(.*?)</section>', text, re.S)
    ns = [int(n) for n, _ in step_blocks]

    # 1 do present and <=60 chars, for every step
    do_lens = []
    do_ok = bool(step_blocks)
    for _, body in step_blocks:
        m = re.search(r'class="fdo"[^>]*>(.*?)</p>', body, re.S)
        t = strip_tags(m.group(1)) if m else ""
        do_lens.append(len(t))
        if not t or len(t) > 60:
            do_ok = False
    results.append((f"1. every step has a do sentence <=60 chars (lengths: {do_lens})", do_ok))

    # 2 done present, for every step
    done_ok = bool(step_blocks)
    for _, body in step_blocks:
        m = re.search(r'class="fdone"[^>]*>(.*?)</p>', body, re.S)
        t = strip_tags(m.group(1)).replace("✅ 完成标准：", "").strip() if m else ""
        if not t:
            done_ok = False
    results.append(("2. every step has a done completion standard", done_ok))

    # 3 prompt blocks (short or folded long) non-empty where present
    prompt_blocks = re.findall(r'<pre class="f(?:long)?prompt">(.*?)</pre>', text, re.S)
    prompt_ok = all(strip_tags(p) for p in prompt_blocks)
    results.append((f"3. every prompt block is non-empty (found {len(prompt_blocks)})", prompt_ok))

    # 4 numbering continuous from 1
    results.append((f"4. step numbers continuous from 1 (found {ns})", ns == list(range(1, len(ns) + 1))))

    # 5 total steps <= 15
    results.append((f"5. total steps <= 15 (found {len(ns)})", 0 < len(ns) <= 15))

    # 6 intro overview exists
    intro_m = re.search(r'class="fintro"[^>]*>(.*?)</div>', text, re.S)
    intro_t = strip_tags(intro_m.group(1)) if intro_m else ""
    results.append((f"6. one-line intro overview exists ({len(intro_t)} chars)", bool(intro_t)))

    failed = 0
    for name, ok in results:
        print(("PASS " if ok else "FAIL ") + name)
        failed += 0 if ok else 1
    print(f"result: {len(results) - failed}/{len(results)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
