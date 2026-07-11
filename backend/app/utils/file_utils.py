"""
File Utilities
"""

from pathlib import Path


def get_extension(filename):

    return Path(filename).suffix.lower()


def get_filename(filename):

    return Path(filename).stem