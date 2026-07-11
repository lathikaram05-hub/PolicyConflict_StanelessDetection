from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class Obligation(BaseModel):
    subject: str = Field(..., description="Who must comply")
    action: str = Field(..., description="The verb constraint")
    object_target: str = Field(..., description="Target of the action")
    scope: str = Field("", description="System boundaries")
    condition: str = Field("", description="Conditions under which it applies")
    strength: str = Field("MUST", description="MUST, SHOULD, MAY")
    frequency: str = Field("", description="Every 90 days, Annually, etc.")
    original_text: str = Field(..., description="The raw paragraph text")
    
class Metadata(BaseModel):
    title: str = ""
    owner: str = ""
    version: str = "1.0"
    review_date: str = ""
    next_review_date: str = ""
    technologies: List[str] = []
    keywords: List[str] = []

class PolicyCreate(BaseModel):
    filename: str
    content_text: str
    metadata: Metadata
    obligations: List[Obligation] = []
    sections: List[Dict[str, str]] = []

class PolicyResponse(PolicyCreate):
    id: str = Field(alias="_id")

    class Config:
        populate_by_name = True
