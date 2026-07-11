"""
=========================================================
FAISS Vector Store
=========================================================
"""

import pickle
import faiss
import numpy as np

from app.core.config import (
    FAISS_INDEX_PATH,
    FAISS_METADATA_PATH
)
faiss_store.add(

embedding,

{

"id": obligation.id,

"text": obligation.original_text,

"policy": obligation.policy_name,

"section": obligation.section

}

)

class FAISSStore:

    def __init__(self):

        self.dimension = 384

        self.index = faiss.IndexFlatIP(
            self.dimension
        )

        self.metadata = []

    # ----------------------------------------------

    def add(
        self,
        embedding,
        metadata
    ):

        vector = np.array(
            [embedding],
            dtype="float32"
        )

        self.index.add(vector)

        self.metadata.append(metadata)

    # ----------------------------------------------

    def search(
        self,
        embedding,
        k=5
    ):

        vector = np.array(
            [embedding],
            dtype="float32"
        )

        scores, indexes = self.index.search(
            vector,
            k
        )

        results = []

        for score, index in zip(
            scores[0],
            indexes[0]
        ):

            if index == -1:
                continue

            results.append({

                "score": float(score),

                "metadata": self.metadata[index]

            })

        return results

    # ----------------------------------------------

    def save(self):

        faiss.write_index(

            self.index,

            str(FAISS_INDEX_PATH)

        )

        with open(

            FAISS_METADATA_PATH,

            "wb"

        ) as file:

            pickle.dump(

                self.metadata,

                file

            )

    # ----------------------------------------------

    def load(self):

        self.index = faiss.read_index(

            str(FAISS_INDEX_PATH)

        )

        with open(

            FAISS_METADATA_PATH,

            "rb"

        ) as file:

            self.metadata = pickle.load(file)


faiss_store = FAISSStore()