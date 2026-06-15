import os
from .ingestion import load_document
from .vector_store import VectorStore

store = VectorStore()

def initialize_rag():
    folder = "data/documents/"
    all_chunks = []

    for file in os.listdir(folder):
        if file.endswith(".txt"):
            path = os.path.join(folder, file)
            all_chunks.extend(load_document(path))

    store.build(all_chunks)
    return store