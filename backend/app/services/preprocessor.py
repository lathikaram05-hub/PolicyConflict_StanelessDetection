"""
=========================================================
Document Preprocessor
=========================================================

Responsible for

• Remove extra spaces
• Remove headers
• Remove page numbers
• Preserve sections
"""

import re


class DocumentPreprocessor:

    def clean(self, text: str):

        text = self.remove_headers(text)

        text = self.remove_page_numbers(text)

        text = self.normalize_spaces(text)

        return text

    # --------------------------------------------------

    def remove_headers(self, text):

        lines = text.split("\n")

        cleaned = []

        for line in lines:

            line = line.strip()

            if len(line) < 2:
                continue

            cleaned.append(line)

        return "\n".join(cleaned)

    # --------------------------------------------------

    def remove_page_numbers(self, text):

        text = re.sub(

            r"Page\s+\d+\s+of\s+\d+",

            "",

            text,

            flags=re.IGNORECASE

        )

        return text

    # --------------------------------------------------

    def normalize_spaces(self, text):

        text = re.sub(r"\s+", " ", text)

        return text.strip()


preprocessor = DocumentPreprocessor()