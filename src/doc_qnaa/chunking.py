from extraction import extract_pdf_text
import re

def header_based_chunking(text):
    chunks = re.split(r'(?=^\d+\.\s+)', text, flags=re.MULTILINE)
    return [chunk.strip() for chunk in chunks if chunk.strip()]

text = extract_pdf_text("doc_qna_sample.pdf")
chunks = header_based_chunking(text)

# Save chunks to a text file
with open("chunks.txt", "w", encoding="utf-8") as f:
    for i, chunk in enumerate(chunks, 1):
        f.write(f"----- Chunk {i} -----\n\n")
        f.write(chunk)
        f.write("\n\n")