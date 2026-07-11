"""
=========================================================
PDF Report Generator
=========================================================
"""

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph
)

from reportlab.lib.styles import getSampleStyleSheet

from app.core.config import REPORT_DIR


class ReportGenerator:

    def generate(

        self,

        result,

        filename

    ):

        report_path = REPORT_DIR / filename

        document = SimpleDocTemplate(

            str(report_path)

        )

        styles = getSampleStyleSheet()

        story = []

        story.append(

            Paragraph(

                "<b>AI Policy Guardian Report</b>",

                styles["Heading1"]

            )

        )

        story.append(

            Paragraph(

                f"Health Score : {result['summary']['score']}",

                styles["Normal"]

            )

        )

        story.append(

            Paragraph(

                f"Status : {result['summary']['status']}",

                styles["Normal"]

            )

        )

        document.build(story)

        return report_path


report_generator = ReportGenerator()