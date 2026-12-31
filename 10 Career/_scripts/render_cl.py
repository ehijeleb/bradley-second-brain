import sys, markdown
src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
body = t[t.index("Bradley Duke\nLondon"):]
if "Back to [[" in body: body = body[:body.index("Back to [[")]
lines = body.strip().split("\n")
head = f"<div class='h'><b>{lines[0]}</b><br>{lines[1]}</div>"
html = markdown.markdown("\n".join(lines[2:]).strip())
css = """@page{size:A4;margin:20mm 22mm}
body{font-family:'Segoe UI',Arial,sans-serif;font-size:10.5pt;line-height:1.42;color:#111;font-variant-ligatures:none}
.h{margin-bottom:14px}p{margin:0 0 9px}"""
open(out, "w", encoding="utf-8").write(f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{head}{html}</body></html>")
