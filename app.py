import streamlit as st
import os
from dotenv import load_dotenv

from pdf_loader import load_and_split_pdfs
from vector_store import create_vector_store
from qa_chain import create_qa_chain

load_dotenv()

st.set_page_config(page_title="Multi-PDF Research Assistant", layout="wide")
st.title("📚 Multi-PDF Research Paper Assistant (Groq)")

uploaded_files = st.file_uploader(
    "Upload Research Papers (PDF)",
    type="pdf",
    accept_multiple_files=True
)

if uploaded_files:
    with st.spinner("Processing PDFs..."):
        pdf_paths = []

        for file in uploaded_files:
            path = f"temp_{file.name}"
            with open(path, "wb") as f:
                f.write(file.read())
            pdf_paths.append(path)

        chunks = load_and_split_pdfs(pdf_paths)
        vector_db = create_vector_store(chunks)
        qa_chain = create_qa_chain(vector_db)

    st.success("PDFs processed successfully!")

    query = st.text_input("Ask a research question:")

    if query:
        with st.spinner("Thinking..."):
            result = qa_chain(query)

        st.subheader("🧠 Answer")
        st.write(result["result"])

        st.subheader("📄 Sources")
        for doc in result["source_documents"]:
            st.write(f"- {doc.metadata.get('source', 'Unknown')}")
