import streamlit as st

from extraction import extract_pdf_text
from chunking import header_based_chunking
from embedding import create_embeddings
from vector_store import create_faiss_index
from rag import ask_question

# Build RAG pipeline
text = extract_pdf_text("doc_qna_sample.pdf")
chunks = header_based_chunking(text)
embeddings = create_embeddings(chunks)
index = create_faiss_index(embeddings)

# UI
st.title("📄 Document QnA using RAG")

question = st.text_input("Ask a question")

if st.button("Submit") and question:
    answer = ask_question(question, index, chunks)
    st.write(answer)