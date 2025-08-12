# MultiChatPDFGenAI

**MultiChatPDFGenAI** is a Streamlit-based web app that lets you upload multiple PDFs, ask natural language questions about their content, and get AI-generated answers.  
It uses **Google Gemini (Generative AI)** for responses, **Sentence Transformers** for embeddings, and **FAISS** for semantic search.

---

## ✨ Features
- 📂 Upload **multiple PDFs** at once.
- 🧠 Generate **semantic embeddings** for document chunks.
- 🔍 Find **most relevant content** using FAISS similarity search.
- 💬 Ask natural language questions and get **context-aware answers** from Gemini.
- ⚡ Lightweight and fast — runs locally.

---

## 🛠 Tech Stack
- **Python**
- **Streamlit** – UI framework
- **Google Generative AI (Gemini)** – LLM for answers
- **Sentence Transformers** – Text embeddings
- **FAISS** – Vector search
- **PyPDF2** – PDF text extraction

---

## 🚀 How It Works
1. **Upload PDFs** – Choose one or more PDF files.
2. **Extract Text** – Reads text from all pages.
3. **Chunking** – Splits text into 500-character segments for better retrieval.
4. **Embeddings** – Generates embeddings using `all-MiniLM-L6-v2`.
5. **Semantic Search** – Uses FAISS to find the most relevant chunks for a question.
6. **AI Answer** – Passes the retrieved chunks + question to Google Gemini for a contextual response.

---

