"""
Policy Model
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class Policy(BaseModel):

    id: Optional[str] = None

    filename: str

    title: str

    owner: Optional[str] = None

    department: Optional[str] = None

    created_at: datetime = datetime.now()

    updated_at: datetime = datetime.now()

    raw_text: str

    status: str = "Uploaded"