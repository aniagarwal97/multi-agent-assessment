"""Build the eight-page, Jenosize-inspired candidate submission."""

import argparse
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import sys

try:
    from pypdf import PdfReader
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (
        BaseDocTemplate, Flowable, Frame, KeepTogether, PageBreak, PageTemplate,
        Paragraph, Spacer, Table, TableStyle,
    )
except ImportError:
    sys.exit("PDF dependencies missing. Run make setup-pdf first.")

ROOT = Path(__file__).resolve().parents[1]
FONT_SOURCES = ["docs/submission/assets/fonts/Inter-Regular.ttf", "docs/submission/assets/fonts/Inter-SemiBold.ttf"]
for name, source in zip(("Inter", "Inter-SemiBold"), FONT_SOURCES):
    pdfmetrics.registerFont(TTFont(name, str(ROOT / source)))

NAVY = colors.HexColor("#000A1E")
CYAN = colors.HexColor("#00D2FF")
BLUE = colors.HexColor("#246BFD")
MINT = colors.HexColor("#37D6BB")
PAPER = colors.HexColor("#F5FAFA")
INK = colors.HexColor("#102137")
MUTED = colors.HexColor("#526273")
LINE = colors.HexColor("#D4E1E5")
DARK_LINE = colors.HexColor("#26415D")
PAGE_W, PAGE_H = A4
MARGIN = 42
WIDTH = PAGE_W - 2 * MARGIN


def styles(dark=False):
    text = PAPER if dark else INK
    muted = colors.HexColor("#B5C7D7") if dark else MUTED
    accent = CYAN if dark else colors.HexColor("#006D91")

    def make(name, size=9.6, leading=13, **kwargs):
        return ParagraphStyle(name, fontName="Inter", fontSize=size,
                              leading=leading, textColor=text, spaceAfter=8, **kwargs)

    return {
        "body": make("body"),
        "lead": make("lead", 12.3, 17.2),
        "heading": ParagraphStyle("heading", fontName="Inter-SemiBold", fontSize=10.8,
                                  leading=14, textColor=accent, spaceBefore=7, spaceAfter=6),
        "title": make("title", 32, 35),
        "subtitle": ParagraphStyle("subtitle", fontName="Inter", fontSize=9.8,
                                   leading=13.5, textColor=muted, spaceAfter=18),
        "table": make("table", 8.7, 11.6),
        "table_header": ParagraphStyle("table_header", fontName="Inter-SemiBold",
                                      fontSize=8.2, leading=11.2, textColor=accent),
        "note": make("note", 9.2, 12.8),
        "code": make("code", 9.3, 13.5),
        "bullet": ParagraphStyle("bullet", fontName="Inter", fontSize=9.6,
                                 leading=13, textColor=text, leftIndent=12,
                                 firstLineIndent=-12, spaceAfter=6),
        "caption": ParagraphStyle("caption", fontName="Inter", fontSize=7.1,
                                  leading=9, textColor=muted),
    }


def para(text, name="body", dark=False):
    return Paragraph(escape(text).replace("\n", "<br/>"), styles(dark)[name])


class MetricStrip(Flowable):
    """Cover metrics are typeset on an open baseline, rather than in cards."""
    def __init__(self):
        super().__init__()
        self.width, self.height = WIDTH, 83

    def draw(self):
        c = self.canv
        for i, (number, label, detail) in enumerate((
            ("04", "WEEK PILOT", "10 of 35 service agents"),
            ("02", "POLICY CATEGORIES", "Delivery and returns"),
            ("25,000", "THB / MONTH CAP", "11,000 proposed; excludes labor"),
        )):
            x = i * WIDTH / 3
            c.setFillColor(CYAN if i != 1 else MINT)
            c.setFont("Inter", 30 if i != 2 else 26)
            c.drawString(x, 45, number)
            c.setFillColor(PAPER)
            c.setFont("Inter-SemiBold", 7.4)
            c.drawString(x, 28, label)
            c.setFillColor(colors.HexColor("#B5C7D7"))
            c.setFont("Inter", 7.6)
            c.drawString(x, 13, detail)
        c.setStrokeColor(DARK_LINE)
        c.line(0, 1, WIDTH, 1)


def make_table(block, dark=False):
    rows = [[para(cell, "table_header" if index == 0 else "table", dark)
             for cell in row] for index, row in enumerate(block["rows"])]
    if abs(sum(block["widths"]) - 1) > 0.001:
        raise ValueError("Table column widths must sum to one.")
    table = Table(rows, colWidths=[part * WIDTH for part in block["widths"]], hAlign="LEFT")
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, 0), (-1, 0), 0.8, CYAN if dark else NAVY),
    ]
    for row in range(1, len(rows)):
        commands.append(("LINEBELOW", (0, row), (-1, row), 0.35, DARK_LINE if dark else LINE))
    table.setStyle(TableStyle(commands))
    return [table, Spacer(1, 10)]


class EvidenceFlow(Flowable):
    """Two clear vector branches on the dark technical page."""
    def __init__(self):
        super().__init__()
        self.width, self.height = WIDTH, 222

    def draw(self):
        c = self.canv

        def node(x, y, w, h, title, detail, accent=CYAN):
            c.setFillColor(colors.HexColor("#091A32"))
            c.setStrokeColor(DARK_LINE)
            c.roundRect(x, y, w, h, 8, fill=1, stroke=1)
            c.setFillColor(accent)
            c.setFont("Inter-SemiBold", 10)
            c.drawCentredString(x + w / 2, y + h - 17, title)
            c.setFillColor(PAPER)
            c.setFont("Inter", 8.2)
            for i, line in enumerate(detail):
                c.drawCentredString(x + w / 2, y + h - 32 - i * 11, line)

        def arrow(points):
            c.setStrokeColor(CYAN)
            c.setFillColor(CYAN)
            c.setLineWidth(0.8)
            p = c.beginPath()
            p.moveTo(*points[0])
            for point in points[1:]:
                p.lineTo(*point)
            c.drawPath(p)
            x, y = points[-1]
            p = c.beginPath()
            p.moveTo(x, y)
            p.lineTo(x - 2.8, y + 4.5)
            p.lineTo(x + 2.8, y + 4.5)
            p.close()
            c.drawPath(p, fill=1, stroke=0)

        middle = WIDTH / 2
        node(middle - 110, 173, 220, 46, "Synthetic ticket", ["Validate ID, question and language"])
        arrow([(middle, 173), (middle, 155)])
        node(middle - 130, 103, 260, 52, "Approved evidence lookup",
             ["Explicit question allowlist + approved KB", "Article ID, version and policy text"])
        w = (WIDTH - 20) / 2
        left, right = w / 2, WIDTH - w / 2
        arrow([(middle, 103), (middle, 88), (left, 88), (left, 66)])
        arrow([(middle, 103), (middle, 88), (right, 88), (right, 66)])
        c.setFillColor(colors.HexColor("#B5C7D7"))
        c.setFont("Inter", 8)
        c.drawCentredString(left, 92, "Unique approved match")
        c.drawCentredString(right, 92, "No usable evidence / unsupported")
        node(0, 4, w, 62, "Draft for review",
             ["Reply + source ID/version/excerpt", "review_required=true; no sending"], MINT)
        node(w + 20, 4, w, 62, "Manual handling",
             ["Reason + null reply/source", "Normal service; no invented answer"])


def blocks_for(block, index):
    kind = block["type"]
    dark = index in {0, 3}
    if kind in {"paragraph", "lead", "heading"}:
        return [para(block["text"], "body" if kind == "paragraph" else kind, dark)]
    if kind == "table":
        return make_table(block, dark)
    if kind == "metrics":
        return [MetricStrip(), Spacer(1, 8)]
    if kind == "flow":
        return [EvidenceFlow(), Spacer(1, 9)]
    if kind in {"bullets", "checklist"}:
        marker = "[ ]" if kind == "checklist" else "-"
        return [para(f"{marker} {item}", "bullet", dark) for item in block["items"]]
    if kind in {"callout", "code"}:
        # Open marginal note, not another filled rectangular card.
        note = Table([[para(block["text"], "code" if kind == "code" else "note", dark)]],
                     colWidths=[WIDTH])
        note.setStyle(TableStyle([
            ("LINEBEFORE", (0, 0), (-1, -1), 1.8, CYAN if dark else BLUE),
            ("LEFTPADDING", (0, 0), (-1, -1), 11),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        return [note, Spacer(1, 10)]
    if kind == "client_update":
        text = (ROOT / "docs/planning/CLIENT_UPDATE.md").read_text(encoding="utf-8")
        body = text.split("**Subject: Pilot scope and your auto-send request**", 1)[1].strip()
        return [para(re.sub(r"\s+", " ", p), dark=dark) for p in body.split("\n\n")]
    raise ValueError(f"Unknown block type: {kind}")


def draw_curve(c, dark):
    c.setStrokeColor(colors.HexColor("#163858") if dark else colors.HexColor("#C2EBF0"))
    c.setLineWidth(0.7)
    p = c.beginPath()
    p.moveTo(PAGE_W - 37, 90)
    p.curveTo(PAGE_W - 45, 270, PAGE_W - 18, 315, PAGE_W - 24, 440)
    p.curveTo(PAGE_W - 30, 610, PAGE_W - 19, 690, PAGE_W + 8, 790)
    c.drawPath(p)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=ROOT / "dist/pdf/jenosize-candidate-submission.pdf")
    args = parser.parse_args()
    content = json.loads((ROOT / "docs/submission/content.json").read_text(encoding="utf-8"))
    if len(content["pages"]) != 8:
        raise ValueError("Submission content must define exactly eight pages.")
    args.output.parent.mkdir(parents=True, exist_ok=True)

    def decorate(c, doc):
        index = doc.page - 1
        if index >= len(content["pages"]):
            raise ValueError("Content overflowed eight pages; reduce density.")
        page = content["pages"][index]
        dark = index in {0, 3}
        c.saveState()
        c.setFillColor(NAVY if dark else PAPER)
        c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        draw_curve(c, dark)
        # Three-color hairline, taken from the website's blue/cyan/mint rhythm.
        for color, x in ((BLUE, 0), (CYAN, PAGE_W / 3), (MINT, 2 * PAGE_W / 3)):
            c.setFillColor(color)
            c.rect(x, PAGE_H - 3, PAGE_W / 3, 3, stroke=0, fill=1)
        c.setFillColor(PAPER if dark else NAVY)
        c.setFont("Inter-SemiBold", 15)
        c.drawString(MARGIN, PAGE_H - 35, "JENOSIZE")
        c.setFillColor(colors.HexColor("#B5C7D7") if dark else MUTED)
        c.setFont("Inter", 7.6)
        c.drawRightString(PAGE_W - MARGIN, PAGE_H - 29, "AI SOFTWARE ENGINEER MANAGER")
        c.drawRightString(PAGE_W - MARGIN, PAGE_H - 40, "Candidate assignment")
        c.setStrokeColor(DARK_LINE if dark else LINE)
        c.line(MARGIN, PAGE_H - 51, PAGE_W - MARGIN, PAGE_H - 51)
        c.setFont("Inter-SemiBold", 7.6)
        c.setFillColor(CYAN if dark else colors.HexColor("#006D91"))
        c.drawString(MARGIN, PAGE_H - 72, page["section"])
        c.setStrokeColor(DARK_LINE if dark else LINE)
        c.line(MARGIN, 53, PAGE_W - MARGIN, 53)
        c.setFillColor(CYAN if dark else NAVY)
        c.setFont("Inter", 10)
        c.drawRightString(PAGE_W - MARGIN, 30, f"{doc.page:02} / 08")
        c.restoreState()

    doc = BaseDocTemplate(str(args.output), pagesize=A4,
                          title=content["title"], author="Candidate submission",
                          subject="Fictional AI service pilot: scope, evidence and management",
                          pageCompression=1)
    frame = Frame(MARGIN, 65, WIDTH, PAGE_H - 151,
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates(PageTemplate(id="submission", frames=[frame], onPage=decorate))
    story = []
    for index, page in enumerate(content["pages"]):
        if index:
            story.append(PageBreak())
        dark = index in {0, 3}
        title_style = styles(dark)["title"]
        if index == 0:
            title_style.fontSize, title_style.leading = 43, 46
        title_markup = escape(page["title"]).replace("\n", "<br/>")
        if index == 0:
            title_markup = title_markup.replace("AI pilot", '<font color="#00D2FF">AI pilot</font>')
        story.append(KeepTogether([
            Paragraph(title_markup, title_style),
            para(page["subtitle"], "subtitle", dark),
        ]))
        for block in page["blocks"]:
            story.extend(blocks_for(block, index))
    doc.build(story)
    reader = PdfReader(args.output)
    if len(reader.pages) != 8:
        raise ValueError(f"Expected eight pages, built {len(reader.pages)}. Adjust content/layout.")
    for number, (page, expected) in enumerate(zip(reader.pages, content["pages"]), 1):
        text = re.sub(r"\s+", " ", page.extract_text())
        if expected["section"] not in text or re.sub(r"\s+", " ", expected["title"]) not in text:
            raise ValueError(f"Unexpected page flow on page {number}.")
    sources = ["docs/submission/content.json", "docs/planning/CLIENT_UPDATE.md", "scripts/build_pdf.py", *FONT_SOURCES]
    receipt = {
        "pdf_sha256": sha256(args.output.read_bytes()).hexdigest(),
        "pages": len(reader.pages),
        "sources": {name: sha256((ROOT / name).read_bytes()).hexdigest() for name in sources},
    }
    args.output.with_suffix(".build.json").write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Built {args.output}: 8 A4 pages. Render and visually inspect before delivery.")


if __name__ == "__main__":
    main()
