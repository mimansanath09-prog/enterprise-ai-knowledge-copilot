# 🏢 Enterprise AI Knowledge Copilot

## 📌 Overview

Enterprise AI Knowledge Copilot is a Streamlit-based Retrieval-Augmented Generation (RAG) application that enables users to upload company documents and ask AI-powered questions.

The system retrieves the most relevant information from uploaded documents and provides contextual answers.

---

## 📸 Application Preview

### Home Screen
![Home Screen](screenshots/home_screen.png)

### AI Response Screen
![Response Screen](screenshots/response_screen.png)

---

## 🚀 Features

- Upload company policy documents
- RAG-style document retrieval
- AI-powered question answering
- PDF and TXT support
- Lightweight vector similarity search
- Streamlit interactive UI

---

## 🛠 Tech Stack

- Python
- Streamlit
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- PyPDF
- Retrieval-Augmented Generation (RAG)

---

## 📂 Project Structure

```bash
enterprise-ai-knowledge-copilot/
│
├── agents/
│   └── rag_agent.py
├── data/
│   └── company_docs/
├── screenshots/
├── vectorstore/
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

## 🌐 Live Demo

🔗 [Open the Live App](https://enterprise-ai-knowledge-copilot-sv8krhe9yvqfuiixyskmj4.streamlit.app)