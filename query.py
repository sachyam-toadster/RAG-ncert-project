from rag_pipeline import ask_question

while True:

    q = input("\nAsk Question: ")

    if q == "exit":
        break

    answer = ask_question(q)

    print("\nAnswer:\n")
    print(answer)