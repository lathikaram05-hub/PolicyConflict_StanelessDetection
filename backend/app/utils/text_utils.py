"""
Text Utilities
"""

import re


def clean_text(text):

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def normalize(text):

    return clean_text(text.lower())