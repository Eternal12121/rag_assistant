def chunk_text(text, chunk_size=1000, overlap=150):
    chunks = []
    start = 0

    # safety check
    if chunk_size <= overlap:
        raise ValueError("chunk_size must be greater than overlap")

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])

        # move forward safely
        start = end - overlap

    return chunks


def load_document(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    text = text.strip()

    if not text:
        raise ValueError(f"Empty document: {file_path}")

    return chunk_text(text)