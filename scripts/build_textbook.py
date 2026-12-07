#!/usr/bin/env python3
"""v4: Render a chapter spec JSON (practice layer, coverage, book prev/next, transcript note, timestamps, asset appendix with usable versions) into a self-contained illustrated HTML chapter.

Usage: build_textbook.py <spec.json> <out.html>
No third-party packages. Diagrams are inline SVG generated from the spec.
"""
import html
import json
import sys

CSS = """
:root{--ink:#2b2620;--muted:#7a7264;--paper:#fffdf7;--card:#ffffff;--accent:#2f7d6b;--accent2:#e8a33d;--line:#e9e2d2}
*{box-sizing:border-box}body{margin:0;background:#f6f1e6;color:var(--ink);font-family:'Noto Sans CJK SC','PingFang SC','Microsoft YaHei',sans-serif;line-height:1.75}
main{max-width:760px;margin:0 auto;padding:28px 20px 56px}
h1{font-size:28px;line-height:1.35;margin:8px 0 6px}
.goal{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--accent2);border-radius:12px;padding:14px 18px;margin:16px 0 24px}
section{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px 22px;margin:0 0 18px}
h2{font-size:19px;margin:0 0 10px;color:var(--accent)}
figure{margin:0;text-align:center}
figcaption{color:var(--muted);font-size:14px;margin-top:8px}
.step{border-left:3px solid var(--accent);padding:2px 0 2px 14px;margin:0 0 14px}
.step b{display:block}
.note{color:var(--muted);font-size:14px}
.conf{border:1px solid var(--line);border-radius:10px;padding:12px 16px;margin:0 0 12px;background:var(--paper)}
.check{background:#eef6f2;border-color:#cfe5da}
pre.code{background:#22201c;color:#f2ead8;border-radius:10px;padding:14px 16px;overflow-x:auto;font-size:13.5px;line-height:1.6;white-space:pre-wrap}
.practice-code{margin:10px 0}
.variant{border:1px dashed var(--accent2);border-radius:10px;padding:12px 16px;background:#fdf6e3;margin-top:12px}
.coverage{color:var(--muted);font-size:13.5px;background:var(--paper);border:1px dashed var(--line);border-radius:10px;padding:10px 14px;margin:0 0 18px}
.booknav{display:flex;justify-content:space-between;gap:12px;margin:0 0 16px;font-size:14px}
.booknav span{color:var(--muted)}
.transcript{color:var(--muted);font-size:13.5px;background:#eef6f2;border:1px dashed #cfe5da;border-radius:10px;padding:10px 14px;margin:0 0 12px}
.timestamps{color:var(--muted);font-size:13.5px;background:var(--paper);border:1px dashed var(--line);border-radius:10px;padding:10px 14px;margin:0 0 18px}
.asset{border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:0 0 14px;background:var(--paper)}
.asset b.asset-title{display:block;font-size:16px;margin-bottom:4px}
.asset-usable{border:1px dashed var(--accent);border-radius:10px;padding:10px 14px;margin-top:10px;background:#eef6f2}
.asset-usable b{display:block;margin-bottom:2px}
.asset-usable .note{display:block;margin-bottom:6px}
.asset-meta{color:var(--muted);font-size:13.5px;margin-bottom:8px}
a{color:var(--accent)}
footer{color:var(--muted);font-size:13px}
"""


def esc(x):
    return html.escape(str(x), quote=True)


def safe_url(u):
    # Only web/mail/anchor URLs may become links. Anything else (notably
    # javascript: or data: URLs smuggled in via an untrusted spec) is
    # neutralised to an in-page anchor instead of a live href.
    u = str(u).strip()
    return u if u.lower().startswith(("http://", "https://", "mailto:", "#")) else "#"


def diagram_svg(d):
    t = d.get("type", "flow")
    if t == "contrast":
        cols = [(d.get("left_title", ""), d.get("left_nodes", [])),
                (d.get("right_title", ""), d.get("right_nodes", []))]
        rows = max(len(c[1]) for c in cols) if cols else 0
        w, h = 680, 70 + rows * 62
        parts = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" xmlns="http://www.w3.org/2000/svg">']
        for ci, (title, nodes) in enumerate(cols):
            x = 20 + ci * 340
            fill = "#fdf3df" if ci == 1 else "#eef1f4"
            parts.append(f'<text x="{x+150}" y="28" text-anchor="middle" font-size="16" font-weight="700" fill="#2b2620">{esc(title)}</text>')
            for ri, n in enumerate(nodes):
                y = 48 + ri * 62
                parts.append(f'<rect x="{x}" y="{y}" width="300" height="44" rx="10" fill="{fill}" stroke="#d8d0bd"/>')
                parts.append(f'<text x="{x+150}" y="{y+28}" text-anchor="middle" font-size="14" fill="#2b2620">{esc(n)}</text>')
                if ri < len(nodes) - 1:
                    parts.append(f'<text x="{x+150}" y="{y+58}" text-anchor="middle" font-size="15" fill="#2f7d6b">↓</text>')
        parts.append("</svg>")
        return "".join(parts)
    nodes = d.get("nodes", [])
    n = max(len(nodes), 1)
    w = max(680, n * 168)
    h = 150 if t == "loop" else 110
    parts = [f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" xmlns="http://www.w3.org/2000/svg">']
    for i, node in enumerate(nodes):
        x = 10 + i * 168
        parts.append(f'<rect x="{x}" y="30" width="148" height="52" rx="12" fill="#eef6f2" stroke="#2f7d6b"/>')
        label = str(node)
        parts.append(f'<text x="{x+74}" y="61" text-anchor="middle" font-size="14" fill="#2b2620">{esc(label)}</text>')
        if i < n - 1:
            parts.append(f'<text x="{x+158}" y="61" text-anchor="middle" font-size="16" fill="#2f7d6b">→</text>')
    if t == "loop" and n > 1:
        parts.append(f'<path d="M {10+ (n-1)*168 +74} 88 C {10+(n-1)*168+74} 138, 84 138, 84 88" fill="none" stroke="#e8a33d" stroke-width="2" marker-end="url(#arr)"/>')
        parts.append('<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="#e8a33d"/></marker></defs>')
        parts.append(f'<text x="{w//2}" y="146" text-anchor="middle" font-size="13" fill="#b57f22">不对就回到第一步，再来一轮</text>')
    parts.append("</svg>")
    return "".join(parts)


def main():
    if len(sys.argv) != 3:
        print("usage: build_textbook.py <spec.json> <out.html>")
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        spec = json.load(fh)
    d = spec.get("diagram", {})
    ex = spec.get("example", {})
    ck = spec.get("check", {})
    steps = "".join(
        f'<div class="step"><b>第{i+1}步 · {esc(s.get("title",""))}</b>{esc(s.get("body",""))}'
        + (f'<div class="note">{esc(s["note"])}</div>' if s.get("note") else "")
        + "</div>"
        for i, s in enumerate(ex.get("steps", []))
    )
    confs = "".join(
        f'<div class="conf"><b>误以为：{esc(c.get("wrong",""))}</b><br>为什么容易这样想：{esc(c.get("why",""))}<br>记住这一句：{esc(c.get("fix",""))}</div>'
        for c in spec.get("confusion", [])
    )
    plain = "".join(f"<p>{esc(p)}</p>" for p in spec.get("plain", []))
    further = "".join(
        f'<li><a href="{esc(safe_url(f.get("url","")))}">{esc(f.get("title",""))}</a> — {esc(f.get("adds",""))}</li>'
        for f in spec.get("further", [])
    )
    sources = "；".join(esc(s) for s in spec.get("sources", []))
    pr = spec.get("practice", {})
    practice_html = ""
    if pr:
        practice_html = (
            f'<section id="practice"><h2>动手练习：{esc(pr.get("run_title",""))}</h2>'
            f'<div class="practice-code"><pre class="code">{esc(pr.get("code",""))}</pre></div>'
            f'<p><b>应该看到：</b>{esc(pr.get("expected",""))}</p>'
            f'<div class="variant"><b>变式练习：</b>{esc(pr.get("variant",""))}</div>'
            + (f'<p class="note">卡住了看这里：{esc(pr["stuck_hint"])}</p>' if pr.get("stuck_hint") else "")
            + "</section>"
        )
    coverage_html = f'<div class="coverage">本章覆盖：{esc(spec.get("coverage",""))}</div>' if spec.get("coverage") else ""
    tr = spec.get("transcript", "")
    transcript_html = ""
    if tr:
        if isinstance(tr, dict):
            tr_parts = []
            if tr.get("source"):
                tr_parts.append(f'来源方式：{esc(tr["source"])}')
            if tr.get("file"):
                tr_parts.append(f'文件：{esc(tr["file"])}')
            note = tr.get("note") or tr.get("failure_reason") or ""
            if note:
                tr_parts.append(esc(note))
            tr_text = " · ".join(tr_parts)
        else:
            tr_text = esc(tr)
        transcript_html = f'<div class="transcript" id="transcript">转录稿：{tr_text}</div>'
    ts_list = spec.get("timestamps", [])
    timestamps_html = ""
    if ts_list:
        ts_items = "；".join(esc(t) for t in ts_list)
        timestamps_html = f'<div class="timestamps">知识点出处：{ts_items}</div>'
    assets_html = ""
    assets = spec.get("assets", [])
    if assets:
        def asset_card(a):
            usable_html = ""
            if a.get("usable"):
                usable_html = (
                    f'<div class="asset-usable"><b>可用版（直接粘贴）</b>'
                    f'<span class="note">可用版已清理标记，可整段复制使用；【】里是你要替换的地方。</span>'
                    f'<pre class="code">{esc(a["usable"])}</pre></div>'
                )
            return (
                f'<div class="asset"><b class="asset-title">{esc(a.get("title",""))}</b>'
                f'<div class="asset-meta">出处：{esc(a.get("timestamp",""))} · 可信度：{esc(a.get("confidence",""))}</div>'
                f'<pre class="code">{esc(a.get("text",""))}</pre>'
                f'<p><b>用途：</b>{esc(a.get("use",""))}</p>'
                f'<p><b>哪里可以改：</b>{esc(a.get("change",""))}</p>'
                f'{usable_html}</div>'
            )
        cards = "".join(asset_card(a) for a in assets)
        assets_html = f'<section id="assets"><h2>资产附录：原文照收</h2>{cards}</section>' 
    bk = spec.get("book", {})
    nav_html = ""
    if bk:
        prev = f'上一课：{esc(bk["prev"])}' if bk.get("prev") else "这是第一课"
        nxt = f'下一课：{esc(bk["next"])}' if bk.get("next") else "这是最后一课"
        nav_html = f'<nav class="booknav"><span>{prev}</span><span>{esc(bk.get("id",""))}</span><span>{nxt}</span></nav>' 
    out = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(spec.get('title',''))} · 图文课本机</title><style>{CSS}</style></head>
<body><main>
<h1>{esc(spec.get('title',''))}</h1>
{nav_html}
<div class="goal"><b>本章一句话：</b>{esc(spec.get('goal',''))}</div>
<section id="diagram"><h2>先看图</h2><figure>{diagram_svg(d)}<figcaption class="diagram-caption">{esc(d.get('caption',''))}</figcaption></figure></section>
<section id="plain"><h2>白话讲解</h2>{plain}</section>
<section id="example"><h2>完整例子：{esc(ex.get('title',''))}</h2><p>{esc(ex.get('intro',''))}</p>{steps}<p><b>这个例子记住一句：</b>{esc(ex.get('summary',''))}</p></section>
{practice_html}
<section id="confusion"><h2>这里最容易懵</h2>{confs}</section>
{coverage_html}
{transcript_html}
{timestamps_html}
<section id="check" class="check"><h2>3 分钟过关检查</h2><p>{esc(ck.get('task',''))}</p><p><b>过关标准：</b>{esc(ck.get('pass_standard',''))}</p><p class="note">没过就回看：{esc(ck.get('reread',''))}</p></section>
{assets_html}
<section id="further"><h2>学完再看</h2><ul>{further}</ul></section>
<footer>来源：{sources} · 由图文课本机 illustrated_textbook_maker 生成</footer>
</main></body></html>"""
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(out)
    print(f"built {sys.argv[2]} ({len(out)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
