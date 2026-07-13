# 🤖 AI Resume Analyzer

An AI-powered Resume Analyzer that enables users to:

- 💬 Chat with their resume using Retrieval-Augmented Generation (RAG)
- 📊 Perform ATS-style resume analysis against a job description
- 🎤 Generate personalized interview questions

Built with Python, Streamlit, Gemini, LangChain, Sentence Transformers, and FAISS.

---

## Features

- Resume Chat using RAG
- ATS Match Score
- Skill Matching
- AI-generated ATS Feedback
- Personalized Interview Questions
- PDF Resume Parsing
- Vector Search with FAISS
- Professional Streamlit UI

---

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- LangChain
- Sentence Transformers
- FAISS
- pdfplumber
- FastAPI (project structure)
- Git & GitHub

---

## Architecture

```
User
   │
   ▼
Streamlit UI
   │
   ▼
Resume Processing Pipeline
   │
   ├── PDF Parsing
   ├── Text Cleaning
   ├── Chunking
   ├── Embeddings
   ├── FAISS Retrieval
   └── Gemini Response
```

---

## Project Structure

```text
Resume-RAG/
├── app/
├── backend/
├── frontend/
├── data/
├── notebooks/
├── requirements.txt
├── README.md
└── .env.example
```

---

## Installation

```bash
git clone <your-repository-url>
cd Resume-RAG
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## Run the App

```bash
streamlit run frontend/streamlit_app.py
```

---

## Screenshots

Add screenshots of:

- Home Page
- Resume Chat
- ATS Analysis
- Interview Questions

---

## Live Demo

Add your Streamlit Community Cloud URL here.

---

## Future Improvements

- FastAPI backend integration
- Authentication
- Database for uploaded resumes
- Docker support

---

## License

MIT License