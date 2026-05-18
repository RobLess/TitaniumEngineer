import marimo

__generated_with = "0.6.0"
app = marimo.App(width="medium", app_title="Intro to RAG")


@app.cell
def __():
    import marimo as mo
    return mo,


@app.cell
def __(mo):
    mo.md(r"""
    # Intro to RAG: Retrieval-Augmented Generation

    > **The problem RAG solves:** LLMs don't know your client's documents.
    RAG fixes this by retrieving relevant context at query time and injecting it into the prompt.

    By the end of this notebook you'll be able to:
    - Load and chunk documents
    - Embed text into vectors
    - Store and query vectors in ChromaDB
    - Build a grounded generation step
    - Understand why chunk size and top-k matter

    **Estimated time:** 40–50 minutes
    """)
    return


@app.cell
def __():
    import os
    from pathlib import Path
    from dotenv import load_dotenv

    load_dotenv(Path("..") / ".env")
    assert os.environ.get("OPENAI_API_KEY") or os.environ.get("ANTHROPIC_API_KEY"), \
        "Set OPENAI_API_KEY or ANTHROPIC_API_KEY in ../.env"
    print("✅ API key found")
    return Path, load_dotenv, os


@app.cell
def __(mo):
    mo.md("---\n## Task 1 — The Retrieval Gap Problem")
    return


@app.cell
def __():
    import litellm

    MODEL = "gpt-4o-mini"
    EMBED_MODEL = "text-embedding-3-small"

    response = litellm.completion(
        model=MODEL,
        messages=[{"role": "user", "content": "What is the current status of the MWFG loan underwriting workstream?"}],
    )
    print("WITHOUT RAG:")
    print(response.choices[0].message.content)
    return EMBED_MODEL, MODEL, litellm


@app.cell
def __(mo):
    mo.md("---\n## Task 2 — Load and Chunk Documents")
    return


@app.cell
def __(Path):
    DATA_DIR = Path(".") / "data"

    documents = []
    for path in DATA_DIR.glob("*.md"):
        documents.append({"source": path.name, "content": path.read_text()})

    for doc in documents:
        print(f"  {doc['source']}: {len(doc['content'])} chars")
    return DATA_DIR, doc, documents, path


@app.cell
def __(documents):
    def chunk_text(text: str, chunk_size: int = 400, overlap: int = 50) -> list[str]:
        chunks = []
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            if end < len(text) and not text[end].isspace():
                last_space = chunk.rfind(' ')
                if last_space > 0:
                    end = start + last_space
                    chunk = text[start:end]
            chunks.append(chunk.strip())
            start = end - overlap
        return [c for c in chunks if c]

    all_chunks = []
    for doc in documents:
        for i, chunk in enumerate(chunk_text(doc["content"])):
            all_chunks.append({"id": f"{doc['source']}_chunk_{i}", "text": chunk, "source": doc["source"]})

    print(f"Total chunks: {len(all_chunks)}")
    return all_chunks, chunk_text


@app.cell
def __(mo):
    mo.md("---\n## Task 3 — Embed and Store in ChromaDB")
    return


@app.cell
def __(EMBED_MODEL, all_chunks, litellm):
    import chromadb

    client = chromadb.Client()
    collection = client.create_collection("mwfg_rag", metadata={"hnsw:space": "cosine"})

    all_embeddings = []
    for i in range(0, len(all_chunks), 50):
        batch = all_chunks[i:i+50]
        resp = litellm.embedding(model=EMBED_MODEL, input=[c["text"] for c in batch])
        all_embeddings.extend(item["embedding"] for item in resp["data"])
        print(f"  Embedded {min(i+50, len(all_chunks))}/{len(all_chunks)}")

    collection.add(
        ids=[c["id"] for c in all_chunks],
        documents=[c["text"] for c in all_chunks],
        embeddings=all_embeddings,
        metadatas=[{"source": c["source"]} for c in all_chunks],
    )
    print(f"Stored {collection.count()} chunks")
    return all_embeddings, chromadb, client, collection


@app.cell
def __(mo):
    mo.md("---\n## Task 4 — Retrieval")
    return


@app.cell
def __(EMBED_MODEL, collection, litellm):
    def retrieve(query: str, k: int = 4) -> list[dict]:
        q_emb = litellm.embedding(model=EMBED_MODEL, input=[query])["data"][0]["embedding"]
        results = collection.query(query_embeddings=[q_emb], n_results=k,
                                   include=["documents", "metadatas", "distances"])
        return [{"text": results["documents"][0][i], "source": results["metadatas"][0][i]["source"],
                 "distance": results["distances"][0][i]} for i in range(len(results["documents"][0]))]

    query = "What is the current status of the loan underwriting workstream?"
    for r in retrieve(query):
        print(f"[{r['source']}, dist={r['distance']:.3f}] {r['text'][:150]}\n")
    return query, retrieve


@app.cell
def __(mo):
    mo.md("---\n## Task 5 — Generation")
    return


@app.cell
def __(MODEL, litellm, retrieve):
    def rag_answer(question: str, k: int = 4) -> str:
        chunks = retrieve(question, k=k)
        context = "\n---\n".join(f"[{c['source']}]\n{c['text']}" for c in chunks)
        resp = litellm.completion(
            model=MODEL,
            messages=[{"role": "user", "content": f"Answer using ONLY this context:\n{context}\n\nQuestion: {question}"}],
        )
        return resp.choices[0].message.content

    print(rag_answer("What is the current status of the MWFG loan underwriting workstream?"))
    return rag_answer,


@app.cell
def __(mo):
    mo.md(r"""
    ---
    ## Activity — Experiment with Chunk Size

    Rebuild the pipeline with different `chunk_size` values (100, 400, 1000) and `k` values (1, 4, 8).

    Ask: *"What is the projected underspend and what caused it?"*

    Record what changes in answer quality and why.
    """)
    return


@app.cell
def __():
    # Your experiments here
    pass
    return


if __name__ == "__main__":
    app.run()
