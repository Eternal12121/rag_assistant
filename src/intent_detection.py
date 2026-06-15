import ollama

def detect_intent(query):
    prompt = f"""
    Classify the query into one of:
    - documents
    - web

    Rules:
    - documents: if question is about uploaded files, PDFs, notes
    - web: if question needs real-time info, news, facts, current data

    Query: {query}

    Respond with only one word: documents or web
    """

    res = ollama.chat(
        model="llama3.1:8b",
        messages=[{"role": "user", "content": prompt}]
    )

    return res["message"]["content"].strip().lower()