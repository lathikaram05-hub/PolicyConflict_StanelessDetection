from pydantic import BaseModel

from typing import List

from app.models.obligation import Obligation


class ProcessingStats(BaseModel):

    chunks_processed: int

    obligations_found: int

    processing_time: float

    average_confidence: float


class ExtractionResult(BaseModel):

    policy_name: str

    obligations: List[Obligation]

    statistics: ProcessingStats