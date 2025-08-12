# pip install streamlit pypdf google-generativeai sentence-transformers faiss-cpu
import os
import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Setup Gemini API Key from environment variable
genai.configure(api_key="")
model = genai.GenerativeModel('gemini-2.5-pro')  

# Load SentenceTransformer model for embeddings
embedder = SentenceTransformer('all-MiniLM-L6-v2')

# Streamlit UI
st.title("Multi-Chat PDF GenAI")
st.write("Upload a PDF file to chat with its content using Google Generative AI.")

# Upload multiple PDF files
uploaded_files = st.file_uploader("Choose PDF files", accept_multiple_files=True, type="pdf")

if not uploaded_files:
    st.warning("Please upload at least one PDF file.")
    st.stop()

# Extract text from all uploaded PDFs
documents = []
for uploaded_file in uploaded_files:
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text
    if text:
        documents.append(text)

if not documents:
    st.error("No text could be extracted from the uploaded PDFs.")
    st.stop()

# Split documents into chunks of 500 characters
all_chunks = []
for doc in documents:
    chunks = [doc[i:i+500] for i in range(0, len(doc), 500)]
    all_chunks.extend(chunks)

# Generate embeddings
embeddings = embedder.encode(all_chunks)

if len(embeddings) == 0:
    st.error("No embeddings could be generated.")
    st.stop()

# Create FAISS index
dimension = embeddings[0].shape[0]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

# User question input
query = st.text_input("Ask a question about the PDF content:")

# Handle button click (with a unique key to avoid error)
if st.button("Get Answer", key="get_answer_btn"):
    if query:
        # Embed the query and retrieve most similar chunks
        query_embedding = embedder.encode([query])
        distances, indices = index.search(np.array(query_embedding), k=5)
        relevant_chunks = "\n\n".join([all_chunks[i] for i in indices[0]])

        # Prepare prompt for Gemini model
        prompt = f"""
        You are a helpful assistant. Answer the question based on the following context:

        {relevant_chunks}

        Question: {query}
        Answer:"""

        # Get response from Gemini
        response = model.generate_content(prompt)
        st.markdown(f"**AI Response:** {response.text}")
    else:
        st.warning("Please enter a question to get an answer.")
#python -m streamlit run multichat_pdf_genai.py