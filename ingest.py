import os
from data_pipeline.pdf_loader import extract_text_from_pdf,extract_chapter_name
from data_pipeline.chunker import chunk_text
from data_pipeline.embedder import generate_embeddings
from vector_store.qdrant_store import create_collection, upload_chunks

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data", "science")


def get_all_pdfs(folder_path):
    pdf_files = []
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            pdf_files.append(os.path.join(folder_path, file))
    return pdf_files


if __name__ == "__main__":
    pdf_paths = get_all_pdfs(DATA_DIR)

    print(f"Found {len(pdf_paths)} PDFs")

    collection_created = False

    for pdf_path in pdf_paths:

        print(f"\nProcessing file: {pdf_path}")

        # 1️⃣ Extract text
        full_text, first_page = extract_text_from_pdf(pdf_path)

        print("Text length:", len(full_text))

        if not full_text.strip():
            print("⚠️ No text extracted, skipping file")
            continue

        # 2️⃣ Extract chapter
        chapter_name = extract_chapter_name(pdf_path)
        print("Detected Chapter:", chapter_name)
    
        # 3️⃣ Chunk text
        chunks = chunk_text(full_text, chapter_name)

        print("Number of chunks:", len(chunks))

        if not chunks:
            print("⚠️ No chunks generated, skipping")
            continue

        # 4️⃣ Generate embeddings
        texts = [doc.page_content for doc in chunks]
        embeddings = generate_embeddings(texts)

        if not embeddings:
            print("⚠️ No embeddings generated")
            continue

        # 5️⃣ Create collection
        if not collection_created:
            vector_size = len(embeddings[0])
            create_collection(vector_size)
            collection_created = True

        # 6️⃣ Upload to Qdrant
        upload_chunks(chunks, embeddings)

        print("✅ File ingested successfully")

    print("\n🎉 All PDFs ingested!")