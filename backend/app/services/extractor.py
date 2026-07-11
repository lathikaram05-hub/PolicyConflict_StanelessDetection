"""
=========================================================
Policy Obligation Extractor
=========================================================

Uses Qwen2.5 to convert policy text into
structured obligations.

Pipeline

Chunk
    ↓
Prompt
    ↓
LLM
    ↓
JSON Repair
    ↓
Validation
    ↓
Obligation Objects
"""

import json
import re

from typing import List

from app.models.obligation import Obligation

from app.services.model_manager import model_manager

from app.core.prompts import OBLIGATION_EXTRACTION_PROMPT

from app.utils.logger import logger


class PolicyExtractor:

    def __init__(self):

        pass

    # ====================================================
    # Public API
    # ====================================================

    def extract(
        self,
        chunks,
        policy_name
    ) -> List[Obligation]:

        obligations = []

        for index, chunk in enumerate(chunks):

            print(f"Extracting Chunk {index+1}")

            result = self.extract_chunk(

                chunk,

                policy_name,

                index + 1

            )

            obligations.extend(result)

        return obligations

    # ====================================================
    # Extract One Chunk
    # ====================================================

    def extract_chunk(

        self,

        chunk,

        policy_name,

        chunk_number

    ):

        prompt = OBLIGATION_EXTRACTION_PROMPT.format(

            policy=chunk

        )

        response = model_manager.generate(prompt)

        json_response = self.parse_json(response)

        obligations = []

        for item in json_response:

            try:

                obligation = Obligation(

                    policy_name=policy_name,

                    section=item.get(

                        "policy_section",

                        f"Chunk {chunk_number}"

                    ),

                    subject=item.get("subject", ""),

                    topic=item.get("topic", ""),

                    action=item.get("action", ""),

                    object=item.get("object", ""),

                    strength=item.get("strength", ""),

                    scope=item.get("scope", ""),

                    frequency=item.get("frequency", ""),

                    condition=item.get("conditions", ""),

                    original_text=item.get(

                        "original_text",

                        ""

                    )

                )

                obligations.append(obligation)

            except Exception as error:

                logger.error(error)

        return obligations

    # ====================================================
    # Parse JSON
    # ====================================================

    def parse_json(self, response):

        response = self.clean_response(response)

        try:

            return json.loads(response)

        except:

            repaired = self.repair_json(response)

            try:

                return json.loads(repaired)

            except:

                return []

    # ====================================================
    # Remove Markdown
    # ====================================================

    def clean_response(self, response):

        response = response.replace(

            "```json",

            ""

        )

        response = response.replace(

            "```",

            ""

        )

        return response.strip()

    # ====================================================
    # JSON Repair
    # ====================================================

    def repair_json(self, text):

        start = text.find("[")

        end = text.rfind("]")

        if start != -1 and end != -1:

            return text[start:end+1]

        return "[]"


extractor = PolicyExtractor()