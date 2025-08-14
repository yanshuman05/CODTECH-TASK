from datetime import datetime
from textwrap import wrap
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
import os
import webbrowser

# Optional: register a nicer font if available
def try_register_font():
    candidate = r"C:\Windows\Fonts\calibri.ttf"
    if os.path.exists(candidate):
        try:
            pdfmetrics.registerFont(TTFont("Nice", candidate))
        except Exception:
            pass

try_register_font()

def header_footer(canvas: Canvas, doc, title="Automated Report"):
    canvas.saveState()
    width, height = A4
    # Header
    canvas.setLineWidth(0.3)
    canvas.setStrokeColorRGB(0.7, 0.7, 0.7)
    canvas.line(15*mm, height - 15*mm, width - 15*mm, height - 15*mm)
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawString(17*mm, height - 12*mm, title[:80])
    # Footer
    canvas.setFont("Helvetica", 9)
    canvas.setFillColorRGB(0.3, 0.3, 0.3)
    page_num = canvas.getPageNumber()
    canvas.drawRightString(width - 17*mm, 12*mm, f"Page {page_num}")
    canvas.drawString(17*mm, 12*mm, datetime.now().strftime("%Y-%m-%d"))
    canvas.restoreState()

def make_paragraph_style(name, font_size=10, leading=None, bold=False):
    styles = getSampleStyleSheet()
    base = styles["BodyText"]
    leading = leading or (font_size + 2)
    return ParagraphStyle(
        name=name,
        parent=base,
        fontName=("Nice" if "Nice" in pdfmetrics.getRegisteredFontNames() else ("Helvetica-Bold" if bold else "Helvetica")),
        fontSize=font_size,
        leading=leading,
        spaceAfter=6,
    )

P_TITLE   = make_paragraph_style("P_TITLE", font_size=20, leading=24, bold=True)
P_SUB     = make_paragraph_style("P_SUB", font_size=11)
P_H1      = make_paragraph_style("P_H1", font_size=14, leading=18, bold=True)
P_BODY    = make_paragraph_style("P_BODY", font_size=10, leading=14)
P_BULLET  = make_paragraph_style("P_BULLET", font_size=10, leading=14)

def para(text, style=P_BODY):
    return Paragraph((text or "").replace("\n", "<br/>"), style)

def bullet_list(items):
    flow = []
    for it in items or []:
        flow.append(Paragraph(f"• {it}", P_BULLET))
    return flow

def build_table(data, col_widths=None):
    if not data:
        return []
    table = Table(data, colWidths=col_widths)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#F2F2F2")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.HexColor("#333333")),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("ALIGN", (0,0), (-1,-1), "LEFT"),
        ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#DDDDDD")),
        ("BOTTOMPADDING", (0,0), (-1,0), 8),
        ("TOPPADDING", (0,0), (-1,0), 8),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
        ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ]))
    return [table, Spacer(1, 6)]

def generate_report(output_path: str, content: dict):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=18*mm,
        rightMargin=18*mm,
        topMargin=22*mm,
        bottomMargin=18*mm,
        title=content.get("title", "Report")
    )
    flow = []

    # Logo
    logo = content.get("logo_path")
    if logo and os.path.exists(logo):
        try:
            img = Image(logo, width=40*mm, height=40*mm, hAlign="LEFT")
            flow.append(img)
            flow.append(Spacer(1, 6))
        except Exception:
            pass

    # Title
    flow.append(para(content.get("title", "Report"), P_TITLE))
    meta = []
    if content.get("author"):
        meta.append(f"Author: {content['author']}")
    if content.get("organization"):
        meta.append(f"Organization: {content['organization']}")
    meta.append(f"Date: {content.get('date') or datetime.now().strftime('%Y-%m-%d')}")
    flow.append(para(" | ".join(meta), P_SUB))
    flow.append(Spacer(1, 8))

    # Abstract
    if content.get("abstract"):
        flow.append(para("Abstract", P_H1))
        flow.append(para(content["abstract"], P_BODY))
        flow.append(Spacer(1, 6))

    # Sections
    for sec in content.get("sections", []):
        if sec.get("heading"):
            flow.append(para(sec["heading"], P_H1))
        if sec.get("body"):
            flow.append(para(sec["body"], P_BODY))
        if sec.get("bullets"):
            flow.extend(bullet_list(sec["bullets"]))
        flow.append(Spacer(1, 4))

    # Table
    tbl = content.get("table")
    if tbl and tbl.get("header"):
        data = [tbl["header"]] + (tbl.get("rows") or [])
        flow.extend(build_table(data, col_widths=[70*mm, 70*mm]))

    # Conclusion
    if content.get("conclusion"):
        flow.append(para("Conclusion", P_H1))
        flow.append(para(content["conclusion"], P_BODY))

    # Build PDF
    doc.build(
        flow,
        onFirstPage=lambda c, d: header_footer(c, d, title=content.get("title", "Report")),
        onLaterPages=lambda c, d: header_footer(c, d, title=content.get("title", "Report")),
    )

if __name__ == "__main__":
    demo = {
        "title": "AUTOMATED REPORT GENERATION",
        "author": "Anshuman Yadav",
        "organization": "Smart Traffic Project",
        "date": datetime.now().strftime("%Y-%m-%d"),
        "logo_path": "",  # e.g., "C:/path/to/logo.png"
        "abstract": (
            "This concise report was generated automatically from Python using ReportLab. "
            "It demonstrates a repeatable template for quick PDF summaries."
        ),
        "sections": [
            {
                "heading": "Introduction",
                "body": "This script creates a professional PDF report quickly and reliably in PyCharm."
            },
            {
                "heading": "Tools Used",
                "body": "Python 3.10+, ReportLab (pip install reportlab)."
            },
            {
                "heading": "Steps Involved",
                "body": "1) Prepare content dict  2) Call generate_report()  3) Share the PDF.",
                "bullets": ["Fast build", "Clean layout", "No external dependencies"]
            },
        ],
        "table": {
            "header": ["Metric", "Value"],
            "rows": [
                ["Build Time", "< 1s on typical PC"],
                ["Pages", "1–2 (auto)"],
                ["Fonts", "System fonts / Helvetica"]
            ]
        },
        "conclusion": "You can plug this into any script or pipeline to auto-generate deliverables."
    }

    out = os.path.abspath("Automated_Report.pdf")
    generate_report(out, demo)
    print(f"Report created: {out}")

    # Open the PDF automatically after creation
    webbrowser.open(out)
