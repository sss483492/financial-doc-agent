from src.bedrock.inference import call_haiku, get_embedding_model
from src.ade_parse.parse_pdf import get_pdf_parse
import streamlit as st
import tempfile
import re
from langchain_core.documents import Document
from src.vector_db.faiss_db import get_context, store_docs

import os

st.set_page_config(page_title="Finance Doc Agent (ADE + Bedrock)", layout="wide")
st.title("🤖 Financial Document Intelligence Agent (ADE + Bedrock + Streamlit)")

if "uploaded_file" not in st.session_state:
    st.session_state.uploaded_files = []
if "allow_upload" not in st.session_state:
    st.session_state.allow_upload = True
if "uploader_key" not in st.session_state:
    st.session_state.uploader_key = 0
if "file_names" not in st.session_state:
    st.session_state.file_names = []

if st.session_state.allow_upload:
    st.session_state.uploaded_files = st.file_uploader("📄 Upload financial documents (PDFs)", key=f"uploader {st.session_state.uploader_key}", type=["pdf"], accept_multiple_files=True)
    if not st.session_state.uploaded_files:
        st.info("Upload one or more financial PDFs to start.")
        st.stop()

query = st.text_area("💬 Ask a financial question or request a summary:", 
                     "How much was the reported net income?")

if st.button("Run Your Query 🚀"):
    if st.session_state.uploaded_files:
        with st.spinner("Running ADE + FAISS + LLM pipeline..."):
            docs = []
            for uploaded_file in st.session_state.uploaded_files:
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
                    temp_file.write(uploaded_file.getbuffer())
                    temp_path = temp_file.name

                    st.session_state.file_names.extend([uploaded_file.name])
                    parse_json = get_pdf_parse(temp_path)
                    markdown = parse_json.get('markdown', None)
                    # Split text by <a id='...'></a> tags and clean
                    chunks = re.split(r"<a id='[^']*'></a>", markdown)
                    
                    # Remove empty or whitespace-only chunks
                    chunks = [chunk.strip() for chunk in chunks if chunk.strip()]

                    docs.extend([Document(page_content=c, metadata={"source": uploaded_file.name}) for c in chunks])
            if docs:
                store_docs(docs, get_embedding_model())
        st.session_state.uploaded_files = []
        st.session_state.allow_upload = False
    context = get_context(query, get_embedding_model())
    st.subheader(f"Files: {', '.join(st.session_state.file_names)}")


    prompt = f"""You are a helpful and informative bot that answers questions using text from the reference documents included below. 
        Be sure to respond in a complete sentence, being short and concise. 
        You are talking to a technical audience, so be sure to be short and 
        strike a friendly and converstional tone. If the passage is irrelevant to the answer, you may ignore it.

        Context: {context}

        Question: {query}
        Please clarify your response.
    """
    with st.spinner("Processing query"):
        llm_response = call_haiku(prompt)
        st.markdown(llm_response)

if not st.session_state.allow_upload:
    if st.button("📤 Upload Documents Again"):
        st.session_state.allow_upload = True
        st.session_state.uploaded_files = []
        st.session_state.uploader_key += 1
        st.session_state.file_names =[]
        st.rerun()

st.markdown("---")
st.caption("🏆 Built for Financial AI Hackathon — Surendra Singh (ADE + LangGraph + Bedrock + FAISS)")