from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import shutil

from app.core.config import UPLOAD_DIR
from app.core.security import validate_upload, sanitize_filename

router = APIRouter()


@router.post("/")
async def upload_policy(file: UploadFile = File(...)):

    valid, message = await validate_upload(file)

    if not valid:
        raise HTTPException(
            status_code=400,
            detail=message
        )

    filename = sanitize_filename(file.filename)

    filepath = os.path.join(
        UPLOAD_DIR,
        filename
    )

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "success": True,
        "filename": filename,
        "filepath": filepath
    }