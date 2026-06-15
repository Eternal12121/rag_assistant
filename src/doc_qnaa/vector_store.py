import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


class VectorStore:
    def __init__(self):
        self.index = None
        self.text_chunks = []

    def build(self, chunks):
        self.text_chunks = chunks

        embeddings = model.encode(chunks)
        embeddings = np.array(embeddings).astype("float32")

        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(embeddings)

    def search(self, query, k=3):
        if self.index is None:
            raise ValueError("FAISS index not built. Call build() first.")

        q_emb = model.encode([query])
        q_emb = np.array(q_emb).astype("float32")

        distances, indices = self.index.search(q_emb, k)

        return [self.text_chunks[i] for i in indices[0]]