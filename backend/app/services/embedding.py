from app.core.config import settings

class EmbeddingService:
    def __init__(self):
        self.model = None
        try:
            from sentence_transformers import SentenceTransformer
            print(f"Loading embedding model: {settings.EMBEDDING_MODEL}")
            self.model = SentenceTransformer(settings.EMBEDDING_MODEL)
            print("Embedding model loaded successfully.")
        except Exception as e:
            print(f"Failed to load embedding model: {e}")

    def get_embedding(self, text: str) -> list[float]:
        if not self.model:
            # Fallback mock embedding of size 384 (standard for bge-small)
            return [0.0] * 384
        
        # Generates normalized embeddings for cosine similarity search
        vector = self.model.encode(text, normalize_embeddings=True)
        return vector.tolist()

embedding_service = EmbeddingService()
