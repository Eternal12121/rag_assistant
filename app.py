import streamlit as st

from src.intent_detection import detect_intent
from src.doc_qnaa.rag_initializer import initialize_rag
from src.doc_qnaa.rag_qa import answer_from_documents, set_store
from src.web_qna.web_qa import answer_from_web

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Intent-Aware RAG Assistant", layout="centered")

st.title("🧠 Intent-Aware RAG Assistant")
st.write("Ask anything — system decides: 📄 Documents or 🌐 Web")

# -----------------------------
# INITIALIZE RAG ONCE
# -----------------------------
if "rag_initialized" not in st.session_state:
    store = initialize_rag()
    set_store(store)
    st.session_state.rag_initialized = True

# -----------------------------
# SESSION MEMORY
# -----------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -----------------------------
# CHAT FUNCTION
# -----------------------------
def chat(query):
    intent = detect_intent(query)

    if intent == "documents":
        answer = answer_from_documents(query)
        mode = "📄 Documents (RAG)"
    else:
        answer = answer_from_web(query)
        mode = "🌐 Web Search"

    return mode, answer

# -----------------------------
# INPUT UI
# -----------------------------
user_input = st.text_input("Enter your question:")

if st.button("Ask"):
    if user_input.strip():

        mode, response = chat(user_input)

        st.session_state.chat_history.append((user_input, mode, response))

        st.success(mode)
        st.write(response)

# -----------------------------
# CHAT HISTORY
# -----------------------------
st.divider()
st.subheader(" Chat History")

for q, mode, a in reversed(st.session_state.chat_history):
    st.markdown(f"**You:** {q}")
    st.markdown(f"**Mode:** {mode}")
    st.markdown(f"**Answer:** {a}")
    st.divider()