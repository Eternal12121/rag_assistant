from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

class VectorStore:
    def __init__(self):
        self.index = None
        self.text_chunks = []

    def build(self, chunks):
        self.text_chunks = chunks
        embeddings = model.encode(chunks)

        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(embeddings))

    def search(self, query, k=3):
        q_emb = model.encode([query])
        distances, indices = self.index.search(np.array(q_emb), k)

        return [self.text_chunks[i] for i in indices[0]]