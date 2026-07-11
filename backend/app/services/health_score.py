"""
=========================================================
Policy Health Score Service
=========================================================

Computes an overall enterprise policy health score.

Health Score starts from 100 and deducts
penalties for different findings.

This score powers:
- Dashboard
- Executive Summary
- Reports
"""

from app.core.constants import (
    MAX_HEALTH_SCORE,
    MIN_HEALTH_SCORE,
    CONFLICT,
    REDUNDANCY,
    STALE,
    CONFLICT_PENALTY,
    REDUNDANCY_PENALTY,
    STALE_PENALTY
)


class HealthScoreService:

    def calculate(self, findings):

        score = MAX_HEALTH_SCORE

        summary = {

            "conflicts": 0,

            "redundancies": 0,

            "stale": 0

        }

        for finding in findings:

            if finding.finding_type == CONFLICT:

                summary["conflicts"] += 1

                score -= SEVERITY_PENALTIES.get(
    finding.severity,
    CONFLICT_PENALTY
)

            elif finding.finding_type == REDUNDANCY:

                summary["redundancies"] += 1

                score -= REDUNDANCY_PENALTY

            elif finding.finding_type == STALE:

                summary["stale"] += 1

                score -= STALE_PENALTY

        score = max(score, MIN_HEALTH_SCORE)

        return {

            "score": score,

            "status": self.status(score),

            "summary": summary

        }

    # -----------------------------------------------------

    def status(self, score):

        if score >= 90:

            return "Excellent"

        if score >= 75:

            return "Good"

        if score >= 50:

            return "Needs Improvement"

        return "Critical"


health_score_service = HealthScoreService()