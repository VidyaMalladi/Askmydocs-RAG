# Evening walkthrough — how AskMyDocs works

We will go one step at a time and run each part.

1. **Documents** — open `data/sample_docs/` and see the knowledge base.
2. **Chunking** — `add_document` splits text into overlapping word windows so context is not cut at boundaries.
3. **Indexing** — TF-IDF gives rare, meaningful words more weight than common words.
4. **Retrieval** — the question becomes a vector; cosine similarity finds the closest chunks.
5. **Answering** — the best chunk is returned with a citation. Low score means “I don't know.”
6. **Execute** — run the three README questions, then the unit tests.
7. **Next upgrade** — replace TF-IDF with embeddings, then add an LLM only after retrieval is measured.

Key interview sentence: “I built retrieval and evaluation guardrails first, so generation is grounded in retrieved evidence rather than model memory.”
