"""
=========================================================
Normalizer
=========================================================

Normalizes obligations before
embedding generation.
"""

import re


class Normalizer:

    def normalize(self, obligation):

        obligation = obligation.lower()

        replacements = {

            "shall": "must",

            "required": "must",

            "mandatory": "must",

            "multi-factor authentication": "mfa",

            "tls1.2": "tls 1.2",

            "tls1.3": "tls 1.3"

        }

        for old, new in replacements.items():

            obligation = obligation.replace(old, new)

        obligation = re.sub(

            r"\s+",

            " ",

            obligation

        )

        return obligation.strip()


normalizer = Normalizer()