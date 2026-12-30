#!/usr/bin/env python3
"""Build pack.html — the whole Amazon SDE-II prep pack as one self-contained HTML page.

Run: python3 ~/notes/amazon-sde2/build_sheet.py
Regenerate after editing any of the .md files.
"""

from __future__ import annotations

import pathlib
import re

import markdown

HERE = pathlib.Path(__file__).resolve().parent
SOURCES = [
    ("README.md", None),
    ("00-amazon-loop.md", "README.md"),
    ("01-30-day-plan.md", "README.md"),
    ("02-lp-stories.md", "README.md"),
    ("03-tracker.md", "README.md"),
    ("04-dsa-sheet.md", "README.md"),
]
OUT = HERE / "pack.html"

MD = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])

CSS = """
:root{--bg:#0d1524;--panel:#121d31;--text:#e8f1ff;--muted:#9db3cf;--accent:#8b7cf6;
      --line:#24344f;--code:#0a1120;}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);
     font:16px/1.65 ui-sans-serif,system-ui,'Segoe UI',Roboto,Arial,sans-serif;}
a{color:#9fc4ff}
.layout{display:flex;max-width:1280px;margin:0 auto}
nav{position:sticky;top:0;align-self:flex-start;height:100vh;overflow:auto;width:260px;
    padding:22px 16px;border-right:1px solid var(--line);background:var(--panel);flex:none}
nav .brand{font-weight:800;letter-spacing:.02em;margin-bottom:14px}
nav .brand small{display:block;color:var(--muted);font-weight:500;margin-top:3px}
nav a{display:block;color:var(--muted);text-decoration:none;font-size:13px;padding:3px 6px;border-radius:6px}
nav a:hover{color:var(--text);background:#1b2942}
nav a.lvl1{color:var(--text);font-weight:700;margin-top:14px;font-size:14px}
main{flex:1;min-width:0;padding:34px 46px 90px;max-width:940px}
h1{font-size:30px;line-height:1.2;margin:46px 0 6px;color:#fff}
h1:first-child{margin-top:0}
h2{font-size:21px;margin:34px 0 10px;padding-top:12px;border-top:1px solid var(--line)}
h3{font-size:16.5px;margin:24px 0 8px;color:#cfe0f8}
p,li{color:#dbe7f7}
strong{color:#fff}
hr{border:0;border-top:1px solid var(--line);margin:30px 0}
blockquote{margin:14px 0;padding:8px 14px;border-left:3px solid var(--accent);
           background:#131f33;color:var(--muted);border-radius:0 8px 8px 0}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.9em;
     background:var(--code);padding:1px 5px;border-radius:5px}
pre{background:var(--code);border:1px solid var(--line);border-radius:10px;padding:14px 16px;overflow:auto}
pre code{background:none;padding:0;font-size:12.5px;line-height:1.5}
table{border-collapse:collapse;width:100%;margin:14px 0;font-size:14px}
th{text-align:left;color:var(--muted);font-weight:600;font-size:12.5px;text-transform:uppercase;
   letter-spacing:.04em;border-bottom:1px solid var(--line);padding:8px 10px}
td{border-bottom:1px solid var(--line);padding:8px 10px;vertical-align:top}
tr:nth-child(even) td{background:#101a2c}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin:18px 0}
@media (max-width:900px){nav{display:none}main{padding:22px 18px 60px}}
@media print{nav{display:none}body{background:#fff;color:#111}main{max-width:none}
  h1,h2,h3,strong,p,li,td,th{color:#111}tr:nth-child(even) td{background:#f5f5f5}
  code,pre{background:#f3f3f3;color:#111}blockquote{background:#f7f7f7;color:#333}}
"""


def render(src: pathlib.Path) -> str:
    MD.reset()
    return MD.convert(src.read_text(encoding="utf-8"))


def toc_for(html: str, offset: int) -> list[str]:
    out = []
    for m in re.finditer(r'<h([12]) id="([^"]+)"[^>]*>(.*?)</h\1>', html, re.S):
        lvl, hid, text = m.group(1), m.group(2), re.sub(r"<[^>]+>", "", m.group(3))
        out.append(f'<a class="lvl{lvl}" href="#{hid}">{text}</a>')
    return out


def main() -> None:
    chunks, toc = [], []
    for name, _ in SOURCES:
        p = HERE / name
        if not p.exists():
            raise SystemExit(f"missing {p}")
        html = render(p)
        toc += toc_for(html, 0)
        chunks.append(f'<section id="sec-{name.split("-")[0]}">{html}</section>')
    nav = "".join(toc)
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Amazon SDE II — 30-day prep pack</title>
<style>{CSS}</style></head>
<body><div class="layout">
<nav><div class="brand">Amazon SDE II<small>30-day prep pack · built 2026-12-30</small></div>{nav}</nav>
<main>{''.join(chunks)}</main>
</div></body></html>"""
    OUT.write_text(doc, encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size/1024:.0f} KB)")


if __name__ == "__main__":
    main()
