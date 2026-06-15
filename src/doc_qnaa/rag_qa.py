store = None

def set_store(s):
    global store
    store = s


def answer_from_documents(query):
    docs = store.search(query)
    context = "\n".join(docs)

    prompt = f"""
    Answer using only context:

    {context}

    Question: {query}
    """

    import ollama
    res = ollama.chat(
        model="llama3.1:8b",
        messages=[{"role": "user", "content": prompt}]
    )

    return res["message"]["content"]