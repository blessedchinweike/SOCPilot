from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.platypus import Spacer


class PDFBuilder:

    @staticmethod
    def build(filename, title, sections):

        doc = SimpleDocTemplate(filename)

        styles = getSampleStyleSheet()

        story = []

        story.append(
            Paragraph(
                title,
                styles["Title"],
            )
        )

        story.append(Spacer(1, 20))

        for heading, body in sections:

            story.append(
                Paragraph(
                    heading,
                    styles["Heading2"],
                )
            )

            story.append(
                Paragraph(
                    body,
                    styles["BodyText"],
                )
            )

            story.append(
                Spacer(1, 12)
            )

        doc.build(story)

        return filename