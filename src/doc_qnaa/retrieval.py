from sentence_transformers import SentenceTransformer
import numpy as np

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve_chunks(query, index, chunks, k=1):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    distances, indices = index.search(
        np.array(query_embedding, dtype=np.float32),
        k
    )

    retrieved_chunks = [chunks[i] for i in indices[0]]

    return retrieved_chunks