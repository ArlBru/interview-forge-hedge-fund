from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet
import sys
st = getSampleStyleSheet()
def deco(c, d):
    c.setFont("Helvetica", 8)
    c.drawString(40, 815, "Prime Broker Statement - Optional Stopping Capital - Q3 2026 - CONFIDENTIAL")
    c.drawString(270, 20, f"Page {d.page} of 3")
rows = [["Trade ID", "Side", "Trade date", "Notional (USD)"]] + \
       [[f"TRD-{i:05d}", ["Buy", "Sell", "Short"][i % 3], f"2026-0{1 + i % 9}-1{i % 9}", f"{(i * 7919) % 90000 + 1000:,}"] for i in range(70)]
story = [Paragraph("Section 4. Trades settled in the quarter", st["Heading2"]),
         Paragraph("The table below lists all trades settled. Notional amounts are gross of commissions. "
                   "Short sales rose after the September sell-off.", st["BodyText"]), Spacer(1, 8),
         Table(rows, repeatRows=1, style=[("GRID", (0, 0), (-1, -1), 0.4, "#888888")]), Spacer(1, 10),
         Paragraph("Section 5. Margin terms", st["Heading2"]),
         Paragraph("Initial margin is 15% of gross notional, rising to 25% if NAV falls "
                   "by more than 15% in a calendar month.", st["BodyText"])]
SimpleDocTemplate(sys.argv[1], pagesize=A4).build(story, onFirstPage=deco, onLaterPages=deco)
