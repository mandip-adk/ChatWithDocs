
# ChatWithDocs

ChatWithDocs is an AI-powered RAG (Retrieval-Augmented Generation) chatbot that allows users to upload PDF documents and ask questions directly from them.

Built using Django, LangChain, FAISS, HuggingFace Embeddings, and Google Gemini AI.

---

# Features

- Upload PDF documents
- AI-powered question answering
- RAG-based document retrieval
- FAISS vector database
- HuggingFace embeddings
- Gemini AI integration
- AJAX chat experience
- Source page citations
- Temporary chat session
- Modern TailwindCSS UI
- No page reload during chat

---

# Tech Stack

- Python
- Django
- LangChain
- FAISS
- HuggingFace Embeddings
- Google Gemini API
- TailwindCSS
- JavaScript Fetch API

---

# Project Structure

```bash
ChatWithDocs/
│
├── chatbot/
├── config/
├── templates/
├── static/
├── faiss_index/
├── temp/
├── manage.py
└── requirements.txt
````

---

# Installation

## Clone Repository

```bash
git clone https://github.com/mandip-adk/ChatWithDocs.git
cd ChatWithDocs
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

---

# Run Server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

---

# How It Works

1. User uploads PDF
2. PDF text is extracted
3. Text is split into chunks
4. Embeddings are generated
5. FAISS stores vectors
6. User asks question
7. Relevant chunks are retrieved
8. Gemini generates final answer

---

# Future Improvements

* Multi-document support
* Chat memory
* Streaming responses
* User authentication
* Ollama local LLM support
* Drag and drop upload
* Dark/light mode toggle
* Docker deployment

---

# Screenshots



---

# Author

Mandip Adhikari

GitHub:
https://github.com/mandip-adk

```
