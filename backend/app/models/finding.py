from typing import Optional
from uuid import uuid4
from datetime import datetime

from pydantic import BaseModel, Field


class Finding(BaseModel):

    id: str = Field(default_factory=lambda: str(uuid4()))

    finding_type: str

    severity: str

    obligation_a_id: str

    obligation_b_id: Optional[str] = None

    policy_a: str

    policy_b: Optional[str] = None

    section_a: Optional[str] = None

    section_b: Optional[str] = None

    description: str

    recommendation: str

    similarity_score: float = 0.0

    confidence: float = 0.0

    llm_reasoning: Optional[str] = None

    created_at: datetime = Field(default_factory=datetime.utcnow)