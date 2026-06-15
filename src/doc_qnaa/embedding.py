from sentence_transformers import SentenceTransformer

# Load model once
model = SentenceTransformer("all-MiniLM-L6-v2")

def create_embeddings(chunks):
    """
    Create embeddings for a list of chunks.

    Args:
        chunks (list): List of text chunks

    Returns:
        embeddings: Numpy array of embeddings
    """
    embeddings = model.encode(chunks)
    return embeddings