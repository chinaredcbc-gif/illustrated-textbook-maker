#!/usr/bin/env python3
"""v4: Render a flow spec JSON (flow mode) into a single self-contained HTML page.

Usage: build_flow.py <flow-spec.json> <out.html>
Spec: {title, intro, steps[]: {n?, title, do, prompt?, prompt_label?,
long_prompt?, note?, done}}. Steps render in order with a persistent
checkbox each (localStorage); long_prompt renders folded in <details>.
No third-party packages. Style follows build_textbook.py (paper background,
dark copy blocks).
"""
import html
import json
import sys

CSS = """
:root{--ink:#2b2620;--muted:#7a7264;--paper:#fffdf7;--card:#ffffff;--accent:#2f7d6b;--accent2:#e8a33d;--line:#e9e2d2}
*{box-sizing:border-box}body{margin:0;background:#f6f1e6;color:var(--ink);font-family:'Noto Sans CJK SC','PingFang SC','Microsoft YaHei',sans-serif;line-height:1.7}
main{max-width:760px;margin:0 auto;padding:24px 18px 56px}
h1{font-size:25px;line-height:1.4}
.fintro{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--accent2);border-radius:12px;padding:12px 18px;margin:16px 0 20px}
.fstep{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 20px;margin:0 0 14px}
.fstep h2{font-size:18px;margin:0 0 6px}
.fstep h2 input{width:17px;height:17px;vertical-align:-2px;margin-right:6px}
.fdo{margin:4px 0 10px}
.fdone{color:var(--accent);font-weight:600;margin:10px 0 0}
.fnote{color:var(--muted);font-size:14px;margin:8px 0 0}
.cp-h{color:var(--muted);font-size:13px;margin:8px 0 4px}
pre.fprompt,pre.flongprompt{background:#22201c;color:#f2ead8;border-radius:10px;padding:12px 14px;overflow-x:auto;font-size:13px;line-height:1.6;white-space:pre-wrap;margin:0 0 10px}
details.flong{margin:0 0 10px}
details.flong summary{cursor:pointer;color:var(--accent);font-weight:600;margin-bottom:6px}
footer{color:var(--muted);font-size:13px;margin-top:18px}
"""


def esc(x):
    return html.escape(str(x), quote=True)


def main():
    if len(sys.argv) != 3:
        print("usage: build_flow.py <flow-spec.json> <out.html>")
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        spec = json.load(fh)
    steps_html = []
    for i, s in enumerate(spec.get("steps", [])):
        # n goes into HTML attributes (data-n / id / data-id): never trust it
        # as text — coerce to int so a hostile spec cannot break out of the
        # attribute and inject markup. Non-numeric n falls back to position.
        try:
            n = int(s.get("n", i + 1))
        except (TypeError, ValueError):
            n = i + 1
        parts = [f'<section class="fstep" data-n="{n}" id="step-{n}">']
        parts.append(f'<h2><label><input type="checkbox" data-id="{n}"> 第{n}步 · {esc(s.get("title", ""))}</label></h2>')
        parts.append(f'<p class="fdo">{esc(s.get("do", ""))}</p>')
        if s.get("prompt"):
            label = s.get("prompt_label") or "复制这段"
            parts.append(f'<div class="cp"><div class="cp-h">{esc(label)}</div><pre class="fprompt">{esc(s["prompt"])}</pre></div>')
        if s.get("long_prompt"):
            label = s.get("prompt_label") or "点开复制完整版"
            parts.append(f'<details class="flong"><summary>{esc(label)}</summary><pre class="flongprompt">{esc(s["long_prompt"])}</pre></details>')
        if s.get("note"):
            parts.append(f'<p class="fnote">{esc(s["note"])}</p>')
        parts.append(f'<p class="fdone">✅ 完成标准：{esc(s.get("done", ""))}</p>')
        parts.append("</section>")
        steps_html.append("".join(parts))
    out = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(spec.get('title', ''))} · 图文课本机流程模式</title><style>{CSS}</style></head>
<body><main>
<h1>{esc(spec.get('title', ''))}</h1>
<div class="fintro">{esc(spec.get('intro', ''))}</div>
{''.join(steps_html)}
<footer>打勾保存在本机浏览器里（localStorage），关掉重开还在。由图文课本机 illustrated_textbook_maker 流程模式生成。</footer>
<script>document.querySelectorAll('input[type=checkbox][data-id]').forEach(cb=>{{const k='flow-'+cb.dataset.id;cb.checked=localStorage.getItem(k)==='1';cb.addEventListener('change',()=>localStorage.setItem(k,cb.checked?'1':'0'))}})</script>
</main></body></html>"""
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(out)
    print(f"built {sys.argv[2]} ({len(out)} bytes, {len(steps_html)} steps)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
