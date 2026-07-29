from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
)

from app.reports.templates import (
    TITLE,
    H1,
    BODY,
)


class PDFBuilder:

    def __init__(self, filename):

        self.doc = SimpleDocTemplate(filename)

        self.story = []

    def title(self, text):

        self.story.append(
            Paragraph(text, TITLE)
        )

        self.story.append(
            Spacer(1, 20)
        )

    def heading(self, text):

        self.story.append(
            Paragraph(text, H1)
        )

        self.story.append(
            Spacer(1, 8)
        )

    def body(self, text):

        self.story.append(
            Paragraph(text, BODY)
        )

        self.story.append(
            Spacer(1, 12)
        )

    def build(self):

        self.doc.build(
            self.story
        )