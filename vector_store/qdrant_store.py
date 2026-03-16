from qdrant_client import QdrantClient
import uuid
from qdrant_client.models import VectorParams, Distance, PointStruct

client = QdrantClient(host="localhost", port=6333)

COLLECTION_NAME = "ncert_books"

def create_collection(vector_size):
    from qdrant_client.models import VectorParams, Distance
    
    collections = client.get_collections().collections
    existing = [c.name for c in collections]

    if COLLECTION_NAME not in existing:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE,
            ),
        )
        print(f"Collection '{COLLECTION_NAME}' created.")
    else:
        print(f"Collection '{COLLECTION_NAME}' already exists.")

def upload_chunks(docs, embeddings, ):

    points = []

    for doc, embedding in zip(docs, embeddings):

        payload = {
            "text": doc.page_content,
            "chapter": doc.metadata.get("chapter"),
            "heading": doc.metadata.get("heading"),
            "subheading": doc.metadata.get("subheading"),
            "subject": "science"
        }

        points.append(
            PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload=payload
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )