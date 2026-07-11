"""
=========================================================
Redundancy Detection Service
=========================================================

Detects duplicate or semantically identical
policy obligations.

Pipeline

Obligation
    ↓
Embedding
    ↓
FAISS Search
    ↓
Similarity > Threshold
    ↓
LLM Verification
    ↓
Finding
"""

from typing import List

from app.models.obligation import Obligation
from app.models.finding import Finding

from app.services.similarity import similarity_service
from app.services.model_manager import model_manager

from app.core.prompts import CONFLICT_DETECTION_PROMPT

from app.core.constants import (
    REDUNDANCY,
    REDUNDANCY_THRESHOLD
)


class RedundancyDetector:

    def detect(
        self,
        obligations: List[Obligation]
    ):

        findings = []

        for obligation in obligations:

            candidates = similarity_service.search(
                obligation,
                top_k=5
            )

            for candidate in candidates:

                metadata = candidate["metadata"]

                if metadata["id"] == obligation.id:
                    continue

                if candidate["score"] < REDUNDANCY_THRESHOLD:
                    continue

                finding = self.verify(
                    obligation,
                    metadata,
                    candidate["score"]
                )

                if finding:
                    findings.append(finding)

        return findings

    # --------------------------------------------------

    def verify(
        self,
        obligation,
        metadata,
        similarity
    ):

        prompt = CONFLICT_DETECTION_PROMPT.format(

            obligation_a=obligation.original_text,

            obligation_b=metadata["text"]

        )

        result = model_manager.generate_json(prompt)

        if not result:
            return None

        if result.get("relationship") != REDUNDANCY:
            return None

        return Finding(

            finding_type=REDUNDANCY,

            severity=result.get(
                "severity",
                "LOW"
            ),

            obligation_a_id=obligation.id,

            obligation_b_id=metadata["id"],

            policy_a=obligation.policy_name,

            policy_b=metadata["policy"],

            section_a=obligation.section,

            section_b=metadata["section"],

            description=result.get(
                "reason",
                ""
            ),

            recommendation=result.get(
                "recommendation",
                ""
            ),

            similarity_score=similarity,

            confidence=similarity,

            llm_reasoning=result.get(
                "reason",
                ""
            )

        )


redundancy_detector = RedundancyDetector()