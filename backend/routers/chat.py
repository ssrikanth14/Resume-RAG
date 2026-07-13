from fastapi import APIRouter, File, Form, UploadFile

router = APIRouter(
    prefix="/chat",
    tags=["Resume Chat"]
)


@router.post("/")
async def chat(
    file: UploadFile = File(...),
    question: str = Form(...)
):
    """
    Placeholder endpoint.
    """

    return {
        "filename": file.filename,
        "question": question,
        "message": "Endpoint working!"
    }