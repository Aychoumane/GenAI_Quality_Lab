
import io
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image as ReportImage,
    Table,
    TableStyle
)


def generate_pdf_report(
    image,
    filename,
    decision,
    score,
    threshold,
    model_name
):

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    story = []

    story.append(
        Paragraph(
            "Rapport de détection d'anomalies",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 0.5 * cm))

    story.append(
        Paragraph(
            "GenAI Quality Lab - Catégorie Bottle",
            styles["Heading2"]
        )
    )

    date = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    data = [
        ["Information", "Résultat"],
        ["Image", filename],
        ["Date", date],
        ["Modèle", model_name],
        ["Score", f"{score:.6f}"],
        ["Seuil", f"{threshold:.6f}"],
        ["Décision", decision]
    ]

    table = Table(data, colWidths=[5 * cm, 11 * cm])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#263B5E")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(table)
    story.append(Spacer(1, 0.8 * cm))

    story.append(
        Paragraph("Image analysée", styles["Heading2"])
    )

    image_buffer = io.BytesIO()
    image.convert("RGB").save(image_buffer, format="PNG")
    image_buffer.seek(0)

    story.append(
        ReportImage(
            image_buffer,
            width=9 * cm,
            height=9 * cm,
            kind="proportional"
        )
    )

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()
