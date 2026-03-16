from retrieval.retriever import retrieve_chunks

query = "What are metals?"

results = retrieve_chunks(query)

for i, r in enumerate(results):
    print(f"\nResult {i+1}")
    print(r[:500])