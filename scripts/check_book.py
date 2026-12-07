#!/usr/bin/env python3
"""Check a whole-book / whole-deliverable HTML file (v4 delivery layer).

Usage: check_book.py <book.html>
Prints one PASS or FAIL line per item, lists the problems found, and
exits 1 if any item fails. This checks the PACKAGE, not the content:
1 single-file self-contained (no href/src to a local sibling file);
2 every in-page anchor href="#x" has a matching id="x";
3 a check-off mechanism exists (checkbox and/or localStorage);
4 zero external resource requests (no http(s) in script/link/img refs).
Plain <a href> reading links are content, not resources, and are allowed.
"""
import re
import sys


def main():
    if len(sys.argv) != 2:
        print("usage: check_book.py <book.html>")
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        text = fh.read()
    results = []
    problems = []

    refs = re.findall(r'(?:href|src)\s*=\s*"([^"]*)"', text) + re.findall(r"(?:href|src)\s*=\s*'([^']*)'", text)

    # 1 single-file: any relative file reference is a dead tap for the user
    local = [r for r in refs if r and not r.startswith(("#", "http://", "https://", "mailto:", "data:", "javascript:", "//"))]
    if local:
        problems.append("local sibling-file references: " + ", ".join(sorted(set(local))))
    results.append((f"1. single-file self-contained (local file refs found: {len(local)})", not local))

    # 2 anchors resolve inside the file
    anchors = [r[1:] for r in refs if r.startswith("#") and len(r) > 1]
    ids = set(re.findall(r'id\s*=\s*"([^"]+)"', text)) | set(re.findall(r"id\s*=\s*'([^']+)'", text))
    missing = sorted(set(a for a in anchors if a not in ids))
    if missing:
        problems.append("anchors with no matching id: " + ", ".join("#" + m for m in missing))
    results.append((f"2. every anchor has a target id (anchors: {len(set(anchors))}, missing: {len(missing)})", not missing))

    # 3 check-off mechanism
    has_checkoff = 'type="checkbox"' in text or "type='checkbox'" in text or "localStorage" in text
    results.append(("3. check-off mechanism present (checkbox / localStorage)", has_checkoff))

    # 4 zero external resource requests (script/link/img only)
    ext = []
    for tag in re.findall(r"<(?:script|link|img)\b[^>]*>", text, re.S):
        m = re.search(r'(?:src|href)\s*=\s*"(https?://[^"]+)"', tag) or re.search(r"(?:src|href)\s*=\s*'(https?://[^']+)'", tag)
        if m:
            ext.append(m.group(1))
    if ext:
        problems.append("external resource requests: " + ", ".join(sorted(set(ext))))
    results.append((f"4. zero external resource requests (found {len(ext)})", not ext))

    failed = 0
    for name, ok in results:
        print(("PASS " if ok else "FAIL ") + name)
        failed += 0 if ok else 1
    for p in problems:
        print("  problem: " + p)
    print(f"result: {len(results) - failed}/{len(results)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
