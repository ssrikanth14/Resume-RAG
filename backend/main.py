from fastapi import FastAPI
from backend.routers.chat import router as chat_router


app = FastAPI(
    title="Resume RAG API",
    description="AI Resume Analyzer API",
    version="1.0.0"
)
app.include_router(chat_router)

@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Resume RAG API is running"
    }