import os
from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from textwrap import wrap

OUTPUT_DIR = "/mnt/data/report_output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def create_pdf_from_markdown(markdown_text: str) -> str:
    path = os.path.join(OUTPUT_DIR, "report.pdf")
    c = canvas.Canvas(path, pagesize=LETTER)
    width, height = LETTER
    lm, rm, tm, bm = 1*inch, 1*inch, 1*inch, 1*inch
    max_width_chars = 95
    y = height - tm

    for raw in markdown_text.splitlines():
        txt = raw.lstrip("# ").replace("**","").replace("*","")
        if not txt.strip():
            y -= 10
            continue
        for line in wrap(txt, width=max_width_chars):
            if y < bm:
                c.showPage()
                y = height - tm
            c.drawString(lm, y, line)
            y -= 14
    c.save()
    return path
