"""Build email-review/index.html from templates/*.md (inbox-style previews). Run: python3 email-review/build.py"""
import html, re, pathlib
T = pathlib.Path(__file__).resolve().parent.parent / "templates"
EMAILS = [("e1n","Email 1 · Welcome · new customer","welcome-email-new-customer.md"),
          ("e1e","Email 1 · Welcome · existing customer","welcome-email-existing-customer.md"),
          ("e2n","Email 2 · Platform access · new customer","turnover-email.md"),
          ("e2e","Email 2 · New properties live · existing customer","turnover-email-existing-customer.md")]

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*\[ (.+?) \]\*\*", r'<span class="btn">\1</span>', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a class="lk" title="{m.group(2)}">{m.group(1)}</a>', s)
    s = re.sub(r"\[([A-Z0-9](?:[^\[\]]|\[[^\[\]]*\])*)\]", r'<mark>[\1]</mark>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\w*])\*(.+?)\*(?!\w)", r"<i>\1</i>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\{\{\s*([\w.]+)\s*\}\}", r'<span class="tok">{{\1}}</span>', s)
    return s

def blocks(lines):
    out, lst = [], None
    def close():
        nonlocal lst
        if lst: out.append(f"</{lst}>"); lst = None
    para = []
    def flush():
        if para: out.append("<p>" + "<br>".join(inline(x) for x in para) + "</p>"); para.clear()
    for ln in lines + [""]:
        m_ol, m_ul = re.match(r"^\d+\.\s+(.*)", ln), re.match(r"^[-*]\s+(.*)", ln)
        if m_ol or m_ul:
            flush(); kind = "ol" if m_ol else "ul"
            if lst != kind: close(); out.append(f"<{kind}>"); lst = kind
            out.append(f"<li>{inline((m_ol or m_ul).group(1))}</li>")
        elif not ln.strip():
            flush()
        elif ln.startswith("```"):
            continue
        else:
            close(); para.append(ln)
    close()
    return "\n".join(out)

def render(key, label, fn):
    txt = (T / fn).read_text()
    head, _, body = txt.partition("\n---\n")
    head_lines = [l for l in head.splitlines() if l and not l.startswith("# ")]
    subj = prev = ""
    lines = []
    for l in body.strip().splitlines():
        if l.startswith("**Subject:**"): subj = l.split("**Subject:**")[1].strip(); continue
        if l.startswith("**Preview text:**"): prev = l.split("**Preview text:**")[1].strip(); continue
        lines.append(l)
    sig_i = next((i for i, l in enumerate(lines) if l.startswith("*Signature")), None)
    sig = ""
    if sig_i is not None:
        sig_lines = [l for l in lines[sig_i+1:] if l.strip()]
        lines = lines[:sig_i]
        sig = ('<div class="sig">' + "<br>".join(inline(l) for l in sig_lines) + "</div>") if sig_lines else \
              '<div class="sig"><span class="tok">{{owner.firstname}} {{owner.lastname}}</span><br>Customer Success, Bonafide<br><a class="lk">Book time with me</a> · <a class="lk">howto.bonafide.ai</a></div>'
    return f'''<section id="{key}"><h2>{label}</h2><div class="note">{blocks(head_lines)}</div>
<div class="mail"><div class="hdr"><div><span>From</span><span class="tok">{{{{owner.firstname}}}}</span> at Bonafide</div>
<div><span>Subject</span><b>{inline(subj)}</b></div><div class="pv"><span>Inbox preview</span>{inline(prev)}</div></div>
<div class="body">{blocks(lines)}{sig}</div></div></section>'''

fmt = (T / "FORMATTING.md").read_text().split("\n", 1)[1]
fmt_html = ""
for sec in re.split(r"\n## ", fmt):
    title, _, rest = sec.partition("\n")
    if not rest.strip(): fmt_html += blocks(sec.strip().splitlines()); continue
    fmt_html += f"<h3>{inline(title)}</h3>" + blocks(rest.strip().splitlines())
oq = (T / "OPEN-QUESTIONS.md").read_text()
rows = [r for r in oq.splitlines() if re.match(r"^\| \d+ \|", r)]
oq_html = "<table><tr><th>#</th><th>Decision</th><th>Detail</th><th>Affects</th></tr>" + "".join(
    "<tr>" + "".join(f"<td>{inline(c.strip())}</td>" for c in r.strip("|").split("|")) + "</tr>" for r in rows) + "</table>"

CSS = """:root{color-scheme:light dark;--bg:light-dark(#fff,#0d1416);--ink:light-dark(#14161a,#e4ebeb);--mut:light-dark(#5b6168,#9aa7a8);--rule:light-dark(#dfe3e6,#26343a);--teal:light-dark(#0b5d63,#4fb3b9);--band:light-dark(#0b5d63,#0a3a3e);--paper:light-dark(#f5f8f8,#132024);--mk:light-dark(#fff1b8,#4a3f10);--link:light-dark(#1a56c4,#8ab4ff)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}
.band{padding:clamp(24px,4vw,48px) max(5vw,16px)}.wrap{max-width:900px;margin:0 auto}
header{background:var(--band);color:#fff}h1{font:700 clamp(32px,4.5vw,46px)/1.05 "Libre Caslon Text",Georgia,serif;margin:0 0 10px}
header p{color:#d4e8e9;margin:6px 0;max-width:68ch}nav{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:18px}nav a{color:#fff;font-weight:600;text-decoration:underline;text-underline-offset:3px}
h2{font:700 26px/1.2 "Libre Caslon Text",Georgia,serif;margin:56px 0 12px;color:var(--teal)}h3{margin:28px 0 6px;font-size:18px}
.note{color:var(--mut);font-size:14px}.note p{margin:4px 0}
.mail{border:1px solid var(--rule);border-radius:10px;overflow:hidden;margin-top:14px;box-shadow:0 1px 3px #0001}
.hdr{background:var(--paper);padding:12px 18px;font-size:14px;border-bottom:1px solid var(--rule)}.hdr div{display:flex;gap:10px;padding:2px 0}.hdr span:first-child{color:var(--mut);width:110px;flex:none}
.pv{color:var(--mut)}
.body{padding:20px 24px;font:15px/1.6 Arial,Helvetica,sans-serif;max-width:640px}.body p{margin:0 0 14px}.body li{margin-bottom:8px}
.lk{color:var(--link);text-decoration:underline;cursor:default}
.btn{display:inline-block;background:var(--teal);color:#fff;padding:9px 18px;border-radius:6px;font-weight:700}
mark{background:var(--mk);color:inherit;padding:0 3px;border-radius:3px}
.tok{font-family:ui-monospace,monospace;font-size:.88em;color:var(--teal)}code{font-size:.9em}
.sig{margin-top:18px;padding-top:12px;border-top:1px solid var(--rule);color:var(--mut);font-size:14px}
table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-bottom:1px solid var(--rule);padding:8px 6px;text-align:left;vertical-align:top}
.guide{font-size:15px}.guide li{margin-bottom:4px}"""

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Onboarding email drafts</title>
<meta name="claude:search" content="Draft customer onboarding emails (v3) shown as inbox previews: a welcome email when a deal closes and a platform access email when the product is ready, in new and existing customer versions, with a formatting and sending guide and the decisions still open. White page, deep teal band.">
<link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text:wght@700&family=Inter:wght@400;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<header class="band"><div class="wrap"><h1>Onboarding email drafts</h1>
<p>Two emails in one thread: a welcome when the deal closes, and platform access when the product is ready, within 7 business days. Each has a new-customer and an existing-customer version.</p>
<p>Shown the way they'd look in an inbox. Blue text is a link (hover to see where it goes). <mark style="color:#14161a;background:#fff1b8">[Highlighted]</mark> items are links or decisions still needed.</p>
<nav><a href="#e1n">Welcome · new</a><a href="#e1e">Welcome · existing</a><a href="#e2n">Platform access · new</a><a href="#e2e">Live · existing</a><a href="#fmt">Formatting and sending</a><a href="#open">Open questions</a></nav></div></header>
<main class="band"><div class="wrap">{"".join(render(*e) for e in EMAILS)}
<section id="fmt"><h2>Formatting and sending</h2><div class="guide">{fmt_html}</div></section>
<section id="open"><h2>Open questions</h2>{oq_html}</section></div></main></body></html>'''
(pathlib.Path(__file__).resolve().parent / "index.html").write_text(page)
print("ok", len(page))
