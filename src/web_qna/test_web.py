from web_qna.web_qa import answer_from_web

query = input("Ask web question: ")

print("\nAnswer:\n")
print(answer_from_web(query))