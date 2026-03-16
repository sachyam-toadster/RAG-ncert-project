from retrieval.retriever import retrieve_chunks
from generation.question_generator import generate_questions


query = "Generate questions from Metals and Non-metals"

contexts = retrieve_chunks(query)

context_text = "\n\n".join(contexts)

questions = generate_questions(context_text)

print(questions)