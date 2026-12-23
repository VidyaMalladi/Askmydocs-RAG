# AskMyDocs — RAG Starter

A small, explainable Retrieval-Augmented Generation (RAG) project built to learn the fundamentals before adding production services.

## What it does
1. Loads documents (`.md`, `.txt`, and `.docx` with no extra installs; `.pdf` after `pip install pypdf`). A reader extracts each file's text in the background — it does not open the Word or PDF app.
2. Splits them into overlapping chunks.
3. Builds a TF-IDF index (no API key required).
4. Retrieves the most relevant chunks for a question.
5. Returns a grounded answer with its source, or **“I don't know”** when confidence is low.

This first version uses extractive answering. The next step is to send retrieved chunks to an LLM and evaluate whether the generated answer stays grounded.

## Run it
```bash
cd askmydocs-rag
PYTHONPATH=src python3 -m askmydocs.cli "What does RAG retrieve before generation?"
PYTHONPATH=src python3 -m askmydocs.cli "Your question" --docs path/to/your-file.docx
PYTHONPATH=src python3 -m askmydocs.cli "Which tool provides governance and lineage?"
PYTHONPATH=src python3 -m askmydocs.cli "What is the capital of Mars colony?"
```

## Test it
```bash
python3 -m unittest discover -s tests -v
```

## Project structure
```text
askmydocs-rag/
├── data/sample_docs/      # sample knowledge base
├── docs/                  # learning walkthrough
├── src/askmydocs/         # chunking, indexing, retrieval, answering, CLI
└── tests/                 # retrieval and unknown-answer tests
```

## Roadmap
- [x] Local document ingestion and chunking
- [x] TF-IDF retrieval with citations
- [x] Unknown-answer guardrail
- [ ] Embedding-based retrieval
- [ ] LLM generation over retrieved context
- [ ] Evaluation set: retrieval accuracy and groundedness
- [ ] Databricks version: Delta tables + Vector Search + MLflow evaluation
- [ ] Simple web UI

## Why this project
Built by Vidya Malladi, a Data Engineer with experience in PySpark, Kafka, AWS, Azure, Snowflake, and Databricks, to connect production data engineering with AI application development.
