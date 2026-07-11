"""
=========================================================
Embedding Service
=========================================================

Responsible for generating vector embeddings
using HuggingFace BGE model.
"""

from typing import List
import numpy as np

from app.services.model_manager import model_manager
from app.models.obligation import Obligation


class EmbeddingService:

    def __init__(self):
        pass

    # -------------------------------------------------
    # Single Text
    # -------------------------------------------------

    def embed_text(self, text: str):

        return model_manager.embed(text)

    # -------------------------------------------------
    # Multiple Texts
    # -------------------------------------------------

    def embed_batch(self, texts: List[str]):

        return model_manager.embed_batch(texts)

    # -------------------------------------------------
    # Obligation
    # -------------------------------------------------

    def embed_obligation(self, obligation: Obligation):

        text = self.obligation_to_text(obligation)

        embedding = self.embed_text(text)

        obligation.embedding = embedding.tolist()

        return obligation

    # -------------------------------------------------
    # List of Obligations
    # -------------------------------------------------

    def embed_obligations(
        self,
        obligations: List[Obligation]
    ):

        texts = []

        for obligation in obligations:

            texts.append(
                self.obligation_to_text(obligation)
            )

        vectors = self.embed_batch(texts)

        for obligation, vector in zip(
            obligations,
            vectors
        ):

            obligation.embedding = vector.tolist()

        return obligations

    # -------------------------------------------------
    # Convert Obligation into Semantic Text
    # -------------------------------------------------

    def obligation_to_text(
        self,
        obligation: Obligation
    ):

        return f"""
Policy : {obligation.policy_name}

Section : {obligation.section}

Topic : {obligation.topic}

Subject : {obligation.subject}

Action : {obligation.action}

Object : {obligation.object}

Strength : {obligation.strength}

Condition : {obligation.condition}

Original :

{obligation.original_text}
"""


embedding_service = EmbeddingService()