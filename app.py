import os
import streamlit as st
from dotenv import load_dotenv

from agents.rag_agent import create_vectorstore, ask_question

load_dotenv()

st.set_page_config(
    page_title="Enterprise AI Knowledge Copilot",
    layout="wide"
)

st.title("🏢 Enterprise AI Knowledge Copilot")
st.write("Upload company documents and ask AI-powered questions using RAG.")

uploaded_files = st.file_uploader(
    "Upload company documents",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

if uploaded_files:
    os.makedirs("data/company_docs", exist_ok=True)

    for uploaded_file in uploaded_files:
        file_path = os.path.join("data/company_docs", uploaded_file.name)

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

    st.success("Documents uploaded successfully!")

    if st.button("Create Knowledge Base"):
        create_vectorstore()
        st.success("Knowledge base created successfully!")

st.divider()

question = st.text_input("Ask a question about your uploaded documents:")

if question:
    with st.spinner("Thinking..."):
        answer = ask_question(question)

    st.subheader("AI Answer")
    st.write(answer)