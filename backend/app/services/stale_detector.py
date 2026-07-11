"""
=========================================================
Stale Policy Detector
=========================================================
"""

from typing import List

from app.models.obligation import Obligation
from app.models.finding import Finding

from app.core.constants import (
    STALE,
    MEDIUM,
    OUTDATED_TECHNOLOGIES
)


class StaleDetector:

    def detect(
        self,
        obligations: List[Obligation]
    ):

        findings = []

        for obligation in obligations:

            text = obligation.original_text.lower()

            for tech, recommendation in OUTDATED_TECHNOLOGIES.items():

                if tech.lower() in text:

                    findings.append(

                        Finding(

                            finding_type=STALE,

                            severity=MEDIUM,

                            obligation_a_id=obligation.id,

                            policy_a=obligation.policy_name,

                            section_a=obligation.section,

                            description=f"Uses outdated technology: {tech}",

                            recommendation=recommendation,

                            similarity_score=1.0,

                            confidence=1.0,

                            llm_reasoning=f"{tech} is outdated according to modern cybersecurity standards."

                        )

                    )

        return findings


stale_detector = StaleDetector()