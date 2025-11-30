# ingest.py
import os
from dotenv import load_dotenv
import chromadb
from chromadb.config import Settings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from utils import extract_text_from_pdf_bytes

load_dotenv()

PERSIST_DIR = os.getenv("CHROMA_DB_PERSIST_DIRECTORY", "./chroma_db")

# ⭐ New Chroma client format (2024+)
chroma_client = chromadb.Client(Settings(
    is_persistent=True,
    persist_directory=PERSIST_DIR
))

def get_collection():
    try:
        return chroma_client.get_collection("kb_agent")
    except:
        return chroma_client.create_collection("kb_agent")

def ingest_pdf_bytes(file_bytes: bytes, filename: str):
    # Extract text
    text = extract_text_from_pdf_bytes(file_bytes)
    if not text.strip():
        raise ValueError("Empty PDF or text not extracted")

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=200)
    chunks = splitter.split_text(text)

    # Embeddings
    embeddings = OpenAIEmbeddings()

    # Collection
    col = get_collection()
    ids = [f"{filename}_{i}" for i in range(len(chunks))]
    metadatas = [{"source": filename, "chunk": i} for i in range(len(chunks))]
    embedded = embeddings.embed_documents(chunks)

    col.add(
        ids=ids,
        documents=chunks,
        embeddings=embedded,
        metadatas=metadatas
    )

    chroma_client.persist()

    return {"status": "success", "chunks": len(chunks)}

def ingest_fileobj(fileobj):
    """ REQUIRED by app.py"""
    file_bytes = fileobj.read()
    return ingest_pdf_bytes(file_bytes, "uploaded_file")
