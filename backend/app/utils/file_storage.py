from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import get_settings


async def save_upload(file: UploadFile, folder: str) -> str:
    settings = get_settings()
    root = Path(settings.upload_dir) / folder
    root.mkdir(parents=True, exist_ok=True)
    suffix = Path(file.filename or "upload.bin").suffix
    destination = root / f"{uuid4().hex}{suffix}"
    contents = await file.read()
    destination.write_bytes(contents)
    return str(destination)

