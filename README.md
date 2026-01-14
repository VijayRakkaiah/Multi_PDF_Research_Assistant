# 📚 RAG - Multi-PDF Research Paper Assistant (Groq-powered)

A **Retrieval-Augmented Generation (RAG)** application that allows you to upload **multiple research papers (PDFs)** and ask **deep, research-oriented questions**. The system retrieves relevant content from all uploaded papers and generates **grounded answers using Groq LLMs**.

This project is highly suitable for **ML / AI / GenAI / Data Scientist roles** and demonstrates practical skills in **LLMs, RAG pipelines, vector databases, and system design**.

---

## 🖼️ Application Screenshot

![Multi-PDF Research Assistant Screenshot](assets/screencapture.png)

---

## 🚀 Key Features

- 📄 Upload **multiple research PDFs** at once
- 🧠 Context-aware **question answering** across all documents
- 🔍 Semantic search using **FAISS vector database**
- 🤖 Powered by **Groq (LLaMA 3)** for fast inference
- 📌 Displays **source documents** for answer traceability
- 🖥️ Simple and clean **Streamlit UI**

---

## 🧠 Architecture Overview

```
PDFs → Text Extraction → Chunking → Embeddings → FAISS Vector Store
                                              ↓
                                      Groq LLM (RAG)
                                              ↓
                                         Answer + Sources
```

---

## 🛠️ Tech Stack

| Component | Technology |
|---------|------------|
| LLM | Groq (LLaMA 3) |
| Framework | LangChain |
| Embeddings | HuggingFace (MiniLM) |
| Vector DB | FAISS |
| PDF Parsing | PyPDF |
| Frontend | Streamlit |

---

⭐ If you find this project useful, consider starring the repository!

