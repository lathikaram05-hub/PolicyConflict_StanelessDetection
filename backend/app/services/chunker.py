"""
=========================================================
Chunking Service
=========================================================

Splits policy into smaller chunks
for LLM processing.
"""

import re


class Chunker:

    def chunk(self, text, chunk_size=500):

        sentences = re.split(

            r"(?<=[.!?])\s+",

            text

        )

        chunks = []

        current = ""

        for sentence in sentences:

            if len(current) + len(sentence) < chunk_size:

                current += sentence + " "

            else:

                chunks.append(current.strip())

                current = sentence

        if current:

            chunks.append(current.strip())

        return chunks


chunker = Chunker()