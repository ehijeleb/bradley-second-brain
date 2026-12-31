import sys, re
from docx import Document
from docx.shared import Pt, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
src, out = sys.argv[1], sys.argv[2]
FS = float(sys.argv[3]) if len(sys.argv) > 3 else 9.5
t = open(src, encoding="utf-8").read()
body = t[t.index("BRADLEY DUKE"):t.index("Back to [[")].strip().split("\n")
doc = Document()
s = doc.sections[0]
s.page_height, s.page_width = Mm(297), Mm(210)
s.top_margin = s.bottom_margin = Mm(11); s.left_margin = s.right_margin = Mm(13)
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(FS)
st.paragraph_format.space_after = Pt(1); st.paragraph_format.space_before = Pt(0)
doc.core_properties.title = "Bradley Duke CV"; doc.core_properties.author = "Bradley Duke"
def runs(p, text):
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if part: r = p.add_run(part); r.bold = (i % 2 == 1)
first = True
for line in body:
    line = line.rstrip()
    if not line: continue
    if first:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(line); r.bold = True; r.font.size = Pt(16); first = False; continue
    if line.startswith("## "):
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6)
        r = p.add_run(line[3:].upper()); r.bold = True; r.font.size = Pt(11)
    elif line.startswith("- "):
        p = doc.add_paragraph(style="List Bullet"); runs(p, line[2:])
    elif "@" in line and "|" in line:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; runs(p, line)
    else:
        p = doc.add_paragraph(); runs(p, line)
lb = doc.styles["List Bullet"]; lb.paragraph_format.space_after = Pt(0); lb.font.size = Pt(FS)
doc.save(out)


