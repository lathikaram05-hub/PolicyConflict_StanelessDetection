import faiss
import numpy as np
import os
import json
from app.core.config import settings
from app.services.embedding import embedding_service

class VectorStore:
    def __init__(self):
        self.dimension = 384
        self.index_path = settings.VECTOR_DB_PATH / "faiss_index.bin"
        self.meta_path = settings.VECTOR_DB_PATH / "faiss_meta.json"
        
        self.metadata = []
        if self.index_path.exists():
            self.index = faiss.read_index(str(self.index_path))
            if self.meta_path.exists():
                with open(self.meta_path, 'r', encoding='utf-8') as f:
                    self.metadata = json.load(f)
        else:
            # IndexFlatIP calculates inner product, equivalent to cosine similarity for normalized vectors
            self.index = faiss.IndexFlatIP(self.dimension)

    def add_texts(self, texts: list[str], metas: list[dict]):
        if not texts:
            return
            
        embeddings = [embedding_service.get_embedding(t) for t in texts]
        vectors = np.array(embeddings).astype('float32')
        
        self.index.add(vectors)
        self.metadata.extend(metas)
        
        self._save()

    def search(self, query: str, k: int = 5):
        if self.index.ntotal == 0:
            return []
            
        query_vector = np.array([embedding_service.get_embedding(query)]).astype('float32')
        distances, indices = self.index.search(query_vector, k)
        
        results = []
        for i, idx in enumerate(indices[0]):
            if idx != -1 and idx < len(self.metadata):
                results.append({
                    "metadata": self.metadata[idx],
                    "score": float(distances[0][i])
                })
        return results

    def _save(self):
        faiss.write_index(self.index, str(self.index_path))
        with open(self.meta_path, 'w', encoding='utf-8') as f:
            json.dump(self.metadata, f)

vector_store = VectorStore()
