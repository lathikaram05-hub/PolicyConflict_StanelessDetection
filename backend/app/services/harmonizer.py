"""
=========================================================
Policy Harmonizer
=========================================================

Uses the LLM to generate a unified policy
from conflicting obligations.
"""

from app.core.prompts import POLICY_HARMONIZATION_PROMPT
from app.services.model_manager import model_manager


class PolicyHarmonizer:

    def harmonize(self, finding):

        prompt = POLICY_HARMONIZATION_PROMPT.format(

            conflict=f"""
Policy A:
{finding.policy_a}

Section:
{finding.section_a}

Description:
{finding.description}


Policy B:
{finding.policy_b}

Section:
{finding.section_b}

Reason:
{finding.llm_reasoning}
"""

        )

        response = model_manager.generate_json(prompt)

        return {

            "harmonized_policy": response.get(

                "harmonized_policy",

                ""

            ),

            "reasoning": response.get(

                "reasoning",

                ""

            ),

            "business_impact": response.get(

                "business_impact",

                ""

            )

        }


harmonizer = PolicyHarmonizer()