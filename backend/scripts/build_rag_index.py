import os
import PyPDF2
import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

COLLECTION_NAME = "innochem_papers"
EMBED_MODEL = "all-MiniLM-L6-v2"

def build_index(papers_dir: str = "backend/data/papers"):
    client = chromadb.PersistentClient(path="./chroma_db")
    embedder = SentenceTransformer(EMBED_MODEL)

    try:
        client.delete_collection(COLLECTION_NAME)
    except:
        pass
    collection = client.create_collection(COLLECTION_NAME)

    docs, metas, ids = [], [], []

    for file_path in Path(papers_dir).glob("*.pdf"):
        source = file_path.stem
        text = ""
        try:
            with open(file_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            continue

        chunks = text.split("\n\n")
        
        chunk_idx = 0
        for chunk in chunks:
            chunk = chunk.strip()
            if len(chunk) < 50:
                continue
            docs.append(chunk)
            metas.append({"source": source, "chunk_id": chunk_idx})
            ids.append(f"{source}_{chunk_idx}")
            chunk_idx += 1

    if docs:
        embeddings = embedder.encode(docs, show_progress_bar=True).tolist()
        collection.add(documents=docs, embeddings=embeddings, metadatas=metas, ids=ids)
    print(f"Indexed {len(docs)} chunks from PDF files in {papers_dir}")

if __name__ == "__main__":
    build_index()
