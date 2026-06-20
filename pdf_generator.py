from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def create_report_pdf(
        filename,
        health_score,
        risk_level,
        english_summary,
        predictions,
        recommendations
):

    pdf = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "AI Health Companion Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            f"Health Score: {health_score}/100",
            styles["Normal"]
        )
    )

    content.append(
        Paragraph(
            f"Risk Level: {risk_level}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "Health Summary",
            styles["Heading2"]
        )
    )

    for item in english_summary:
        content.append(
            Paragraph(item, styles["Normal"])
        )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "Disease Predictions",
            styles["Heading2"]
        )
    )

    for item in predictions:
        content.append(
            Paragraph(item, styles["Normal"])
        )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "Recommendations",
            styles["Heading2"]
        )
    )

    for item in recommendations:
        content.append(
            Paragraph(item, styles["Normal"])
        )

    pdf.build(content)