"""
=========================================================
Application Security Utilities
=========================================================

• Validates uploaded files
• Prevents path traversal
• Checks file size
• Checks supported extensions
"""

import os
import re

from fastapi import UploadFile

from app.core.config import (
    MAX_FILE_SIZE,
    SUPPORTED_EXTENSIONS
)


# ---------------------------------------------------------
# Safe Filename
# ---------------------------------------------------------

def sanitize_filename(filename: str) -> str:
    """
    Removes unsafe characters from uploaded filenames.
    """

    filename = os.path.basename(filename)

    filename = re.sub(
        r"[^a-zA-Z0-9._-]",
        "_",
        filename
    )

    return filename


# ---------------------------------------------------------
# Validate Upload
# ---------------------------------------------------------

async def validate_upload(file: UploadFile):

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in SUPPORTED_EXTENSIONS:

        return False, (
            f"Unsupported file type: {extension}"
        )

    content = await file.read()

    size = len(content)

    await file.seek(0)

    if size > MAX_FILE_SIZE:

        return False, (
            f"File exceeds "
            f"{MAX_FILE_SIZE // (1024*1024)} MB."
        )

    return True, "Valid file"