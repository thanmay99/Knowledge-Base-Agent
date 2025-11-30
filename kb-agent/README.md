# Knowledge Base Agent — PDF RAG (Streamlit MVP)

## What it is
A simple Knowledge Base Agent that ingests PDF documents, builds vector embeddings, and answers natural language questions using Retrieval-Augmented Generation (RAG). The app is a Streamlit UI for uploading PDFs, ingesting them into Chroma vector store, and querying the knowledge base.

## Features
- Upload multiple PDFs
- Chunking and embeddings (OpenAI embeddings)
- Vector store using Chroma (persisted to disk)
- Retrieval + LLM answer with source citations
- Simple Streamlit UI for demo and submission

## Tech stack
- Python 3.10+
- LangChain (embeddings + helper utils)
- OpenAI (Embeddings + LLM)
- ChromaDB (local persistent vector DB)
- Streamlit (UI)
- pypdf (PDF parsing)

## Setup (local)
1. Create and activate a Python virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
