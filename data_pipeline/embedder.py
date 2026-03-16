import os
from sentence_transformers import SentenceTransformer

# Load model once (global)
model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")


def generate_embeddings(chunks):
    # If chunks are LangChain Document objects
    if not chunks:
        print("⚠️ No chunks found, skipping embedding")
        return []
    if hasattr(chunks[0], "page_content"):
        chunks = [doc.page_content for doc in chunks]
        
    embeddings = model.encode(
        chunks,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True
    )
    return embeddings.tolist()