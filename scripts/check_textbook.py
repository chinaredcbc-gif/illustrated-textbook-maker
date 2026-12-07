#!/usr/bin/env python3
"""Check a rendered textbook chapter (v4) for the 16 required items.

Usage: check_textbook.py <chapter.html>
Prints one PASS or FAIL line per item and exits 1 if any item fails.
v1 had 7 items (presence only). v2 adds: density limit, one-sentence goal,
practice layer (exists / runnable+expected / variant), reread pointer,
and an honest coverage note. v3 adds: transcript note (13), asset appendix
with at least one asset card (14), and a source position / timestamp for
the knowledge point (15). v4 adds: every asset card carries a usable
version block (16).
"""
import re
import sys


def main():
    if len(sys.argv) != 2:
        print("usage: check_textbook.py <chapter.html>")
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        text = fh.read()
    results = []

    # 1 diagram
    results.append(("1. knowledge diagram is inline SVG", "<svg" in text))
    # 2 caption
    cap = re.search(r'class="diagram-caption"[^>]*>([^<]+)<', text)
    results.append(("2. diagram caption tells what to look at", bool(cap and len(cap.group(1).strip()) >= 10)))
    # 3 plain exists
    plain_m = re.search(r'id="plain">(.*?)</section>', text, re.S)
    results.append(("3. plain explanation section exists", bool(plain_m)))
    # 4 plain not dense: <=4 paragraphs and <=1200 chars of text
    if plain_m:
        paras = plain_m.group(1).count("<p>")
        plain_text = re.sub(r"<[^>]+>", "", plain_m.group(1)).strip()
        results.append((f"4. plain not dense (paragraphs={paras}<=4, chars={len(plain_text)}<=1200)", paras <= 4 and len(plain_text) <= 1200))
    else:
        results.append(("4. plain not dense (no plain section)", False))
    # 5 goal one sentence
    goal_m = re.search(r'本章一句话：</b>([^<]+)<', text)
    results.append(("5. goal is one do-able sentence (<=80 chars)", bool(goal_m and len(goal_m.group(1).strip()) <= 80)))
    # 6 worked example steps
    step_count = text.count('class="step"')
    results.append((f"6. worked example has at least 3 steps (found {step_count})", step_count >= 3))
    # 7 practice exists
    prac_m = re.search(r'id="practice">(.*?)</section>', text, re.S)
    results.append(("7. practice section exists", bool(prac_m)))
    # 8 practice runnable + expected
    if prac_m:
        has_code = '<pre class="code">' in prac_m.group(1) and len(re.sub(r"<[^>]+>", "", prac_m.group(1)).strip()) >= 30
        has_expected = "应该看到" in prac_m.group(1)
        results.append(("8. practice has runnable block and expected result", bool(has_code and has_expected)))
    else:
        results.append(("8. practice has runnable block and expected result", False))
    # 9 variant
    results.append(("9. practice has a variant exercise", bool(prac_m and "变式练习" in prac_m.group(1))))
    # 10 confusion >=2
    conf_count = text.count('class="conf"')
    results.append((f"10. confusion section has at least 2 items (found {conf_count})", conf_count >= 2))
    # 11 check pass standard + reread pointer
    results.append(("11. check has pass standard and reread pointer", "过关标准" in text and 'id="check"' in text and "没过就回看" in text))
    # 12 links only after further + coverage note
    further_at = text.find("学完再看")
    first_link = text.find("<a href")
    links_ok = further_at != -1 and (first_link == -1 or first_link > further_at)
    results.append(("12. links only after 学完再看 and coverage note present", bool(links_ok and "本章覆盖" in text)))
    # 13 transcript note (v3)
    results.append(("13. transcript note present (转录稿 block)", 'id="transcript"' in text and "转录稿" in text))
    # 14 asset appendix with >=1 card (v3)
    asset_count = text.count('class="asset"')
    results.append((f"14. asset appendix exists with at least 1 asset card (found {asset_count})", 'id="assets"' in text and asset_count >= 1))
    # 15 source position: timestamps block, or a timestamp inside the coverage note (v3)
    cov_m = re.search(r'class="coverage"[^>]*>(.*?)</div>', text, re.S)
    cov_has_ts = bool(cov_m and re.search(r"\d+:\d{2}", cov_m.group(1)))
    results.append(("15. knowledge point has source position (timestamps block or timestamp in coverage)", 'class="timestamps"' in text or cov_has_ts))
    # 16 every asset card has a non-empty usable version block (v4)
    usable_blocks = re.findall(r'class="asset-usable"[^>]*>(.*?)</div>', text, re.S)
    usable_ok = asset_count >= 1 and len(usable_blocks) >= asset_count and all(re.sub(r"<[^>]+>", "", b).strip() for b in usable_blocks)
    results.append((f"16. every asset card has a usable version block (cards {asset_count}, usable blocks {len(usable_blocks)})", usable_ok))

    failed = 0
    for name, ok in results:
        print(("PASS " if ok else "FAIL ") + name)
        failed += 0 if ok else 1
    print(f"result: {len(results) - failed}/{len(results)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
