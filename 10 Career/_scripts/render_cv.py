import sys, re, markdown
src, out = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
body = t[t.index("BRADLEY DUKE"):t.index("Back to [[")].strip()
lines = body.split("\n")
name = lines[0]; rest = "\n".join(lines[1:]).strip()
contact, rest = rest.split("\n", 1)
html = markdown.markdown(rest.strip())
css = """
@page{size:A4;margin:11mm 13mm}
body{font-family:'Segoe UI',Arial,sans-serif;font-size:9.4pt;line-height:1.32;color:#111;font-variant-ligatures:none}
h1{font-size:17pt;margin:0;text-align:center;letter-spacing:1px}
.c{text-align:center;margin:2px 0 6px;font-size:9pt}
h2{font-size:10.5pt;border-bottom:1px solid #444;margin:8px 0 3px;padding-bottom:1px;text-transform:uppercase}
p{margin:2px 0}ul{margin:1px 0 3px 16px;padding:0}li{margin:1px 0}
"""
open(out, "w", encoding="utf-8").write(f"<html><head><meta charset='utf-8'><title>Bradley Duke CV</title><style>{css}</style></head><body><h1>{name}</h1><div class='c'>{contact}</div>{html}</body></html>")

