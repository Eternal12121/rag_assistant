import ollama
from retrieval import retrieve_chunks

def ask_question(query, index, chunks):
    
    retrieved_chunks = retrieve_chunks(
        query,
        index,
        chunks,
        k=1
    )

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
Answer the question using ONLY the context below.

Context:
{context}

Question:
{query}

Answer:
"""

    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]