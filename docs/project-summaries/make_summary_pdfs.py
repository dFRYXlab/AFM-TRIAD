"""Render each challenge's submission/PROJECT_SUMMARY.md to a compact PDF with one real result figure.
Content is taken verbatim from the markdown; no numbers are added here."""
import re, sys
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Image, Table, TableStyle, FrameBreak
from reportlab.lib import colors
from PIL import Image as PILImage

ROOT = Path(__file__).resolve().parents[2]
JOBS = {
  "challenge-2.10": "challenges/challenge-2.10/figures/fig02_temperature_programme_internal_states.png",
  "challenge-1.12": "challenges/challenge-1.12/figures/fig03_genuine_vs_artifacts.png",
  "challenge-1.14": "challenges/challenge-1.14/figures/Fig04_measurement_accuracy.png",
}
base = dict(fontName="Helvetica", fontSize=7.6, leading=9.4)
S = {
 "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=13, leading=15.5, spaceAfter=3, textColor=colors.HexColor("#1b2a4a")),
 "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=9, leading=11, spaceBefore=4, spaceAfter=1.5, textColor=colors.HexColor("#1f5fa8")),
 "h3": ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=8, leading=10, spaceBefore=2),
 "p": ParagraphStyle("p", spaceAfter=2.2, **base),
 "li": ParagraphStyle("li", leftIndent=8, bulletIndent=1, spaceAfter=1, **base),
 "cap": ParagraphStyle("cap", fontName="Helvetica-Oblique", fontSize=6.8, leading=8.2, spaceAfter=3, textColor=colors.HexColor("#444444")),
 "tb": ParagraphStyle("tb", fontName="Helvetica", fontSize=6.6, leading=7.8),
}
def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<i>\1</i>", t)
    t = re.sub(r"`(.+?)`", r"<font face='Courier'>\1</font>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", t)
    return t
def build(name, fig):
    md = (ROOT/f"challenges/{name}/submission/PROJECT_SUMMARY.md").read_text(encoding="utf-8").splitlines()
    story, table, first_h2 = [], [], True
    def flush():
        nonlocal table
        if table:
            rows = [[Paragraph(inline(c.strip()), S["tb"]) for c in r.strip().strip("|").split("|")] for r in table if not re.match(r"^\|?\s*:?-+", r.strip())]
            n = max(len(r) for r in rows); rows = [r+[""]*(n-len(r)) for r in rows]
            t = Table(rows, repeatRows=1, hAlign="LEFT", colWidths=[(84*mm)/n]*n)
            t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.25,colors.grey),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e8eef7")),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),2),("RIGHTPADDING",(0,0),(-1,-1),2),("TOPPADDING",(0,0),(-1,-1),1),("BOTTOMPADDING",(0,0),(-1,-1),1)]))
            story.extend([t, Spacer(1,3)]); table = []
    for line in md:
        if line.strip().startswith("|"): table.append(line); continue
        flush()
        if not line.strip() or line.strip() == "---": continue
        if line.startswith("# "): story.append(Paragraph(inline(line[2:]), S["h1"])); continue
        if line.startswith("## "):
            if first_h2:
                w, h = PILImage.open(ROOT/fig).size; W = 84*mm
                story.append(Image(str(ROOT/fig), width=W, height=W*h/w))
                story.append(Paragraph(f"Representative project-generated result figure ({Path(fig).name}); see the challenge figure gallery for the full caption.", S["cap"]))
                first_h2 = False
            story.append(Paragraph(inline(line[3:]), S["h2"])); continue
        if line.startswith("### "): story.append(Paragraph(inline(line[4:]), S["h3"])); continue
        m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)", line)
        if m: story.append(Paragraph(inline(m.group(1)), S["li"], bulletText="•")); continue
        story.append(Paragraph(inline(line.strip()), S["p"]))
    flush()
    out = ROOT/f"docs/project-summaries/AFM-TRIAD-{name.replace('challenge-','Challenge-')}-Project-Summary.pdf"
    doc = BaseDocTemplate(str(out), pagesize=A4, leftMargin=12*mm, rightMargin=12*mm, topMargin=11*mm, bottomMargin=11*mm,
        title=f"AFM TRIAD {name} project summary", author="dFRYX LAB")
    fw = (A4[0]-24*mm-6*mm)/2; fh = A4[1]-22*mm
    frames = [Frame(12*mm, 11*mm, fw, fh, id="L", leftPadding=0, rightPadding=0), Frame(18*mm+fw, 11*mm, fw, fh, id="R", leftPadding=0, rightPadding=0)]
    def foot(c, d):
        c.setFont("Helvetica", 6.5); c.setFillColor(colors.grey)
        c.drawString(12*mm, 6*mm, f"AFM TRIAD · dFRYX LAB · {name} · https://github.com/dFRYXlab/AFM-TRIAD · page {d.page}")
    doc.addPageTemplates([PageTemplate(frames=frames, onPage=foot)])
    doc.build(story)
    from pypdf import PdfReader
    print(out.name, len(PdfReader(str(out)).pages), "pages")
for k, v in JOBS.items(): build(k, v)
