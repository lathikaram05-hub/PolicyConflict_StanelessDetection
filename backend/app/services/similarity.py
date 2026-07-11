"""
=========================================================
Semantic Similarity Service
=========================================================
"""

from app.database.faiss_store import (
    faiss_store
)

from app.services.embeddings import (
    embedding_service
)


class SimilarityService:

    def search(
        self,
        obligation,
        top_k=5
    ):

        embedding = obligation.embedding

        if embedding is None:

            obligation = embedding_service.embed_obligation(
                obligation
            )

            embedding = obligation.embedding

        return faiss_store.search(

            embedding,

            top_k

        )


similarity_service = SimilarityService()