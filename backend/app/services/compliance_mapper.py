"""
=========================================================
Compliance Mapper
=========================================================

Maps every obligation against

• ISO27001
• GDPR
• NIST
• CIS

using the LLM.
"""

from typing import List

from app.models.obligation import Obligation
from app.models.compliance import ComplianceMapping

from app.services.model_manager import model_manager

from app.core.prompts import (
    COMPLIANCE_MAPPING_PROMPT
)


class ComplianceMapper:

    def map_obligation(
        self,
        obligation: Obligation
    ):

        prompt = COMPLIANCE_MAPPING_PROMPT.format(

            obligation=obligation.original_text

        )

        response = model_manager.generate_json(prompt)

        if not response:

            return ComplianceMapping(

                obligation_id=obligation.id

            )

        return ComplianceMapping(

            obligation_id=obligation.id,

            iso27001=response.get(
                "ISO27001",
                []
            ),

            gdpr=response.get(
                "GDPR",
                []
            ),

            nist=response.get(
                "NIST",
                []
            ),

            cis=response.get(
                "CIS",
                []
            )

        )

    # -----------------------------------------------

    def map_all(
        self,
        obligations: List[Obligation]
    ):

        mappings = []

        for obligation in obligations:

            mappings.append(

                self.map_obligation(
                    obligation
                )

            )

        return mappings


compliance_mapper = ComplianceMapper()