from typing import Optional
from uuid import uuid4
from datetime import datetime

from pydantic import BaseModel, Field


class Obligation(BaseModel):

    id: str = Field(default_factory=lambda: str(uuid4()))

    policy_name: str

    section: Optional[str] = None

    subject: str

    topic: str

    action: str

    object: Optional[str] = None

    strength: str

    scope: Optional[str] = None

    frequency: Optional[str] = None

    condition: Optional[str] = None

    original_text: str

    chunk_number: int = 0

    page_number: int = 0

    confidence: float = 1.0

    embedding: Optional[list] = None

    metadata: dict = {}

    created_at: datetime = Field(default_factory=datetime.utcnow)