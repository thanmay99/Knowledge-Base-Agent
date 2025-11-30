# agent_core.py
from dotenv import load_dotenv
load_dotenv()
import os
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

# Load LLM
llm = ChatOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    model="gpt-4o-mini",
    temperature=0
)

# Load FAISS DB from disk if exists
def load_vector_db():
    if os.path.exists("vector_store"):
        return FAISS.load_local(
            "vector_store",
            HuggingFaceEmbeddings(),
            allow_dangerous_deserialization=True
        )
    return None

vector_db = load_vector_db()

def add_document(text, metadata={}):
    global vector_db

    embeddings = HuggingFaceEmbeddings()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)

    docs = splitter.split_documents([
        Document(page_content=text, metadata=metadata)
    ])

    if vector_db is None:
        vector_db = FAISS.from_documents(docs, embeddings)
    else:
        vector_db.add_documents(docs)

    vector_db.save_local("vector_store")

def answer_question(question):
    if vector_db is None:
        return "No knowledge base found. Please upload documents first."

    retriever = vector_db.as_retriever(search_kwargs={"k": 3})

    # NEW working API (2025)
    docs = retriever.invoke(question)

    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"""
You are a Knowledge Base Assistant.

Context:
{context}

Question: {question}

Provide a clear and concise answer.
"""
    response = llm.invoke(prompt)
    return response.content