from intent_detection import detect_intent
from doc_qnaa.rag_qa import answer_from_documents
from web_qna.web_qa import answer_from_web

def chat(query):
    intent = detect_intent(query)

    if intent == "documents":
        answer = answer_from_documents(query)
    else:
        answer = answer_from_web(query)

    return f"[Mode: {intent}]\n\n{answer}"


if __name__ == "__main__":
    while True:
        q = input("You: ")
        print(chat(q))