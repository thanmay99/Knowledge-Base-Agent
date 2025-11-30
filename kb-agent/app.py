import streamlit as st
import os
from agent_core import add_document, answer_question
from utils import extract_text_from_pdf_bytes

st.set_page_config(page_title="Knowledge Base AI Agent", layout="wide")

st.title("📚 Knowledge Base AI Agent")
st.write("Upload documents and ask questions — the AI will answer from your knowledge base.")

# --- Document Upload ---
st.header("📄 Upload Documents")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    with st.spinner("Extracting text..."):
        file_bytes = uploaded_file.read()
        text = extract_text_from_pdf_bytes(file_bytes)

    if text.strip():
        with st.spinner("Adding to vector store..."):
            add_document(text, metadata={"filename": uploaded_file.name})
        st.success(f"Uploaded and indexed: **{uploaded_file.name}**")
    else:
        st.error("Could not extract text from this PDF.")

# --- Question Answering ---
st.header("❓ Ask a Question About Your Documents")

question = st.text_input("Enter your question")

if st.button("Get Answer"):
    if not question.strip():
        st.warning("Please type a question.")
    else:
        with st.spinner("Thinking..."):
            response = answer_question(question)
        st.subheader("💡 Answer:")
        st.write(response)
