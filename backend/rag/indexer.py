import os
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

    for txt_file in Path(papers_dir).glob("*.txt"):
        source = txt_file.stem
        chunks = txt_file.read_text(encoding="utf-8").split("\n\n")

        for i, chunk in enumerate(chunks):
            chunk = chunk.strip()
            if len(chunk) < 50:
                continue
            docs.append(chunk)
            metas.append({"source": source, "chunk_id": i})
            ids.append(f"{source}_{i}")

    if docs:
        embeddings = embedder.encode(docs, show_progress_bar=True).tolist()
        collection.add(documents=docs, embeddings=embeddings, metadatas=metas, ids=ids)
    print(f"Indexed {len(docs)} chunks from {papers_dir}")
