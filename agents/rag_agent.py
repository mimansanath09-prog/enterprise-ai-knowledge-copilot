import os
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_PATH = "data/company_docs"

documents = []
file_names = []


def load_documents():
    global documents, file_names
    documents = []
    file_names = []

    for file in os.listdir(DATA_PATH):
        file_path = os.path.join(DATA_PATH, file)

        if file.endswith(".txt"):
            with open(file_path, "r", encoding="utf-8") as f:
                documents.append(f.read())
                file_names.append(file)

        elif file.endswith(".pdf"):
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            documents.append(text)
            file_names.append(file)

    return documents


def create_vectorstore():
    load_documents()
    return True


def ask_question(question):
    if not documents:
        load_documents()

    if not documents:
        return "No documents found. Please upload documents first."

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(documents + [question])

    similarity = cosine_similarity(vectors[-1], vectors[:-1])
    best_match_index = similarity.argmax()

    context = documents[best_match_index]

    return f"""
Based on the uploaded document:

{context}

Answer:
The most relevant information related to your question is from: {file_names[best_match_index]}
"""