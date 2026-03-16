from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

COLLECTION_NAME = "ncert_books"

client = QdrantClient("localhost", port=6333)

model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")


def retrieve_chunks(query, top_k=5):

    query_vector = model.encode(query).tolist()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=top_k
    )

    contexts = []
    seen = set()

    for point in results.points:
        text = point.payload["text"]

        if text not in seen:
            contexts.append(text)
            seen.add(text)

    return contexts