"""
Compliance Mapping Model
"""

from pydantic import BaseModel


class ComplianceMapping(BaseModel):

    obligation_id: str

    iso27001: list = []

    gdpr: list = []

    nist: list = []

    cis: list = []