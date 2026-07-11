"""
=========================================================
Conflict Detection Service
=========================================================

Pipeline

Obligation
      ↓
Embedding
      ↓
FAISS Search
      ↓
LLM Verification
      ↓
Finding
"""

from typing import List

from app.models.finding import Finding
from app.models.obligation import Obligation

from app.services.similarity import similarity_service
from app.services.model_manager import model_manager

from app.core.prompts import (
    CONFLICT_DETECTION_PROMPT
)

from app.core.constants import (
    CONFLICT,
    REDUNDANCY
)


class ConflictDetector:

    def __init__(self):

        pass

    # -------------------------------------------------

    def detect(
        self,
        obligations: List[Obligation]
    ):

        findings = []

        for obligation in obligations:

            similar = similarity_service.search(
                obligation,
                top_k=5
            )

            for candidate in similar:

                metadata = candidate["metadata"]

                # Skip self comparison
                if metadata["id"] == obligation.id:
                    continue

                finding = self.verify(
                    obligation,
                    metadata,
                    candidate["score"]
                )

                if finding is not None:
                    findings.append(finding)

        return findings

    # -------------------------------------------------

    def verify(
        self,
        obligation,
        candidate,
        similarity
    ):

        prompt = CONFLICT_DETECTION_PROMPT.format(

            obligation_a=obligation.original_text,

            obligation_b=candidate["text"]

        )

        result = model_manager.generate_json(
            prompt
        )

        if not result:
            return None

        relationship = result.get(
            "relationship",
            ""
        )

        if relationship not in [

            CONFLICT,

            REDUNDANCY

        ]:

            return None

        finding = Finding(

            finding_type=relationship,

            severity=result.get(
                "severity",
                "LOW"
            ),

            policy_a=obligation.policy_name,

            policy_b=candidate["policy"],

            description=result.get(
                "reason",
                ""
            ),

            recommendation=result.get(
                "recommendation",
                ""
            ),

            confidence=similarity

        )

        return finding


conflict_detector = ConflictDetector()