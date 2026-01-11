from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

def split_text(text, chunk_size=800, overlap=150):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

def build_knowledge_base(text):
    chunks = split_text(text)

    embedder = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = embedder.encode(chunks)

    index = faiss.IndexFlatL2(len(embeddings[0]))
    index.add(np.array(embeddings))

    return index, chunks, embedder

def ask_question(index, chunks, embedder, question):
    query_vector = embedder.encode([question])
    _, indices = index.search(query_vector, k=6)

    context = "\n".join(chunks[i] for i in indices[0])

    prompt = f"""
Answer the question using ONLY the context below.

Context:
{context}

Question:
{question}
"""
    from ollama import chat
    response = chat(model="llama3", messages=[{"role": "user", "content": prompt}])
    return response["message"]["content"]
