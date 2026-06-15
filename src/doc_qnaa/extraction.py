import fitz  # PyMuPDF

def extract_pdf_text(pdf_path: str) -> str:
    doc = fitz.open(pdf_path)
    full_text = ""

    for page in doc:
        full_text += page.get_text("text") + "\n"

    doc.close()
    return full_text.strip()

text = extract_pdf_text("doc_qna_sample.pdf")

print(text[:500])