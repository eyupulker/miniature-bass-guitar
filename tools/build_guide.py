"""Render docs/yapim-kilavuzu.md and docs/arsiv/GECE-NOTU-22-EKIM.md as printable HTML pages next to them."""
import pathlib

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = """
:root{--ink:#1d1a19;--muted:#6b625e;--line:#e4dcd6;--candy:#b3121f;--bg:#fbf8f5}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:860px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:1.9rem;margin:.2em 0 .4em;color:var(--candy)}
h2{margin-top:2.2em;padding-top:.6em;border-top:3px solid var(--candy)}
h3{margin-top:1.6em;background:#fff;border:1px solid var(--line);border-left:6px solid var(--candy);padding:8px 12px;border-radius:6px}
table{border-collapse:collapse;width:100%;margin:.8em 0;font-size:.93rem;background:#fff}
th,td{border:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
th{background:#f3ece6}
code{background:#f1e9e2;padding:1px 4px;border-radius:4px;font-size:.9em}
pre{background:#f1e9e2;padding:10px;border-radius:6px;overflow-x:auto}
blockquote{margin:1em 0;padding:8px 14px;background:#fff4e0;border-left:4px solid #e0a020;border-radius:4px}
img{max-width:100%}
@media print{body{background:#fff;font-size:12pt}h2{break-before:page}h3{break-after:avoid}table,blockquote{break-inside:avoid}a{color:inherit}}
"""

for name in ("yapim-kilavuzu", "arsiv/GECE-NOTU-22-EKIM"):
    src = ROOT / "docs" / f"{name}.md"
    body = markdown.markdown(src.read_text(), extensions=["tables", "fenced_code", "sane_lists"])
    body = body.replace('yapim-kilavuzu.md"', 'yapim-kilavuzu.html"')
    title = src.read_text().splitlines()[0].lstrip("# ").strip()
    html = (f'<!doctype html><html lang="tr"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>'
            f"<style>{CSS}</style></head><body><main>{body}</main></body></html>")
    (ROOT / "docs" / f"{name}.html").write_text(html)
    print("wrote", f"docs/{name}.html")
