
import os
import shutil

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI


from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")


def process_pdf(pdf_path):

    # Delete old FAISS index first
    if os.path.exists("faiss_index"):
        shutil.rmtree("faiss_index")

    # Load PDF
    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    # Split text
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    docs = text_splitter.split_documents(documents)

    # Create embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Create vector DB
    vectorstore = FAISS.from_documents(docs, embeddings)

    # Save locally
    vectorstore.save_local("faiss_index")

    return "PDF processed successfully"


def ask_question(question):

    # Check if FAISS exists
    if not os.path.exists("faiss_index"):

        return {
            "answer": "No document uploaded.",
            "sources": []
        }

    # Load embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Load vector DB
    vectorstore = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    # Search relevant chunks
    docs = vectorstore.similarity_search(question, k=3)

    # Combine context
    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    # Collect source pages
    sources = []

    for doc in docs:

        page = doc.metadata.get("page", "Unknown")

        if isinstance(page, int):
            sources.append(f"Page {page + 1}")
        else:
            sources.append("Unknown Page")

    # Remove duplicates
    sources = list(set(sources))

    # Gemini model
    model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0.3
    )

    # Prompt
    prompt = f"""
    Answer the question using ONLY the provided context.

    Context:
    {context}

    Question:
    {question}
    """

    # Generate answer
    response = model.invoke(prompt)

    return {
        "answer": response.content,
        "sources": sources
    }


