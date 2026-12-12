import json
import csv
import matplotlib.pyplot as plt
from pathlib import Path
from decimal import Decimal
from datetime import datetime

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch

from app.db import run_select


OUT_DIR = Path("outputs")
OUT_DIR.mkdir(exist_ok=True)

BASE_DIR = Path(__file__).resolve().parent

LOGO_PATH = BASE_DIR / "logo_fiir.jpg"

BASE_NAME = "Top_Produse_Vandute"
PDF_PATH = OUT_DIR / f"{BASE_NAME}.pdf"
CSV_PATH = OUT_DIR / f"{BASE_NAME}.csv"
JSON_PATH = OUT_DIR / f"{BASE_NAME}.json"
CHART_PATH = OUT_DIR / f"{BASE_NAME}_chart.png"




def normalize(v):
    if isinstance(v, Decimal):
        x = float(v)
        return int(x) if x.is_integer() else x
    return v


def fetch_data():
    sql = """
    SELECT p.nume_produs, SUM(oi.cantitate) total_qty
    FROM detalii_comanda oi
    JOIN produs p ON p.id_produs = oi.id_detalii
    GROUP BY p.id_produs, p.nume_produs
    ORDER BY total_qty DESC
    """
    rows = run_select(sql)
    return [{"name": r[0], "total_qty": normalize(r[1])} for r in rows]



def export_csv(data):
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "total_qty"])
        writer.writeheader()
        writer.writerows(data)




def export_json(data):
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)



import numpy as np

def generate_chart(data):
    top_data = data[:30]

    names = [d["name"] for d in top_data]
    values = [d["total_qty"] for d in top_data]

    plt.figure(figsize=(12, 6))
    plt.bar(names, values)

    plt.title("Top 30 produse vandute")
    plt.xlabel("Produs")
    plt.ylabel("Cantitate")

    max_val = int(max(values))
    plt.yticks(np.arange(0, max_val + 1, 1))

    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()
    plt.savefig(str(CHART_PATH))
    plt.close()




def generate_pdf(data):
    doc = SimpleDocTemplate(str(PDF_PATH), pagesize=A4)
    elements = []

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        name="TitleStyle",
        parent=styles["Heading1"],
        fontSize=18,
        spaceAfter=20
    )

    normal_style = styles["Normal"]


    if LOGO_PATH.exists():
        logo = Image(str(LOGO_PATH), width=1.5 * inch, height=1.5 * inch)
        elements.append(logo)
        elements.append(Spacer(1, 20))


    elements.append(Paragraph("Raport Business Intelligence", title_style))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph("Top Produse Vandute", styles["Heading2"]))
    elements.append(Spacer(1, 15))


    intro_text = f"""
    Acest raport prezinta analiza produselor vandute in cadrul aplicatiei Shop Manager.
    Datele sunt agregate din tabela comenzilor si sunt ordonate descrescator in functie de cantitatea totala vanduta.
    Raport generat la data: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    """
    elements.append(Paragraph(intro_text, normal_style))
    elements.append(Spacer(1, 20))


    table_data = [["Produs", "Cantitate"]]
    for d in data:
        table_data.append([d["name"], d["total_qty"]])

    table = Table(table_data, colWidths=[300, 100])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2c3e50")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#ecf0f1")),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 25))


    if CHART_PATH.exists():
        chart = Image(str(CHART_PATH), width=6 * inch, height=4 * inch)
        elements.append(chart)

    doc.build(elements)



def main():
    data = fetch_data()

    if not data:
        print("Nu exista date.")
        return

    export_csv(data)
    export_json(data)
    generate_chart(data)
    generate_pdf(data)

    print("Raport complet generat in folderul:", OUT_DIR.resolve())


if __name__ == "__main__":
    main()
