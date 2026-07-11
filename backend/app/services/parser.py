"""
=========================================================
Document Parser
=========================================================

Supports:

- PDF
- DOCX
- TXT
- Markdown

Returns plain text.
"""

from pathlib import Path

import fitz
from docx import Document


class DocumentParser:

    def __init__(self):
        pass

    # --------------------------------------------------

    def parse(self, filepath: str):

        extension = Path(filepath).suffix.lower()

        if extension == ".pdf":
            return self._parse_pdf(filepath)

        elif extension == ".docx":
            return self._parse_docx(filepath)

        elif extension == ".txt":
            return self._parse_txt(filepath)

        elif extension == ".md":
            return self._parse_markdown(filepath)

        raise ValueError(
            f"Unsupported file format {extension}"
        )

    # --------------------------------------------------

    def _parse_pdf(self, filepath):

        document = fitz.open(filepath)

        text = ""

        for page in document:

            text += page.get_text()

            text += "\n"

        document.close()

        return text

    # --------------------------------------------------

    def _parse_docx(self, filepath):

        document = Document(filepath)

        paragraphs = []

        for paragraph in document.paragraphs:

            paragraphs.append(paragraph.text)

        return "\n".join(paragraphs)

    # --------------------------------------------------

    def _parse_txt(self, filepath):

        with open(filepath, "r", encoding="utf-8") as file:

            return file.read()

    # --------------------------------------------------

    def _parse_markdown(self, filepath):

        with open(filepath, "r", encoding="utf-8") as file:

            return file.read()


document_parser = DocumentParser()