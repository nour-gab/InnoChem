import os
import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq

class RAGRetriever:
    def __init__(self, chroma_path: str = "./chroma_db"):
        client = chromadb.PersistentClient(path=chroma_path)
        # Create the collection on first run to avoid runtime errors
        self.collection = client.get_or_create_collection("innochem_papers")
        try:
            self.embedder = SentenceTransformer("all-MiniLM-L6-v2")
        except Exception as e:
            print(f"[RAG] Failed to load embedder: {e}. Using no-embed fallback.")
            self.embedder = None
        self.groq_key = os.environ.get("GROQ_API_KEY", "")

    def query(self, text: str, n_results: int = 3) -> list[dict]:
        if self.embedder is None:
            return []

        embedding = self.embedder.encode([text]).tolist()
        results = self.collection.query(
            query_embeddings=embedding,
            n_results=n_results,
            include=["documents", "metadatas", "distances"],
        )
        
        chunks = []
        # Safely extract documents, metadatas, and distances avoiding IndexErrors if collection is empty
        docs = results.get("documents", [[]])[0] if results.get("documents") else []
        metas = results.get("metadatas", [[]])[0] if results.get("metadatas") else []
        dists = results.get("distances", [[]])[0] if results.get("distances") else []

        for doc, meta, dist in zip(docs, metas, dists):
            chunks.append(f"Source: {meta['source']}\\nContent: {doc}")

        context_str = "\\n\\n".join(chunks)

        if not self.groq_key:
            return [{"text": c, "source": "Raw Retrieve", "distance": 0.0} for c in chunks]

        client = Groq(api_key=self.groq_key)
        
        prompt = f"""You are an expert textile chemist and assistant analyzing SC-CO2 dyeing compatibility.

Use ONLY the following context from academic papers to answer the question: '{text}'.

Context:
{context_str}

Please strictly adhere to the following rules:
1. Explain the SC-CO2 dyeing compatibility of the molecule or provide relevant insights.
2. Explicitly outline the reasoning and tools conceptually used for this analysis.
3. Use strict **MLA level citation format** when referencing the sources provided in the context (mention authors/source directly in text).

Answer:
"""

        try:
            completion = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
            )
            llm_response = completion.choices[0].message.content
        except Exception as e:
            llm_response = f"Error calling Groq API: {e}\\n\\nRaw context chunks:\\n{context_str}"

        return [{"text": llm_response, "source": "Groq LLM Synthesis", "distance": 0.0}]
