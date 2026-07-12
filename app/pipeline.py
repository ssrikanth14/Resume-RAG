import tempfile

from app.core.parser import extract_text
from app.core.preprocessing import clean_text
from app.core.chunking import split_into_chunks
from app.core.embeddings import generate_embeddings
from app.core.vector_store import create_faiss_index
from app.rag import answer_question


def process_resume(uploaded_file, question):
    """
    Complete Resume RAG Pipeline
    """

    # Save uploaded PDF temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(uploaded_file.read())
        temp_path = temp_file.name

    # Extract text
    text = extract_text(temp_path)

    # Clean
    cleaned = clean_text(text)

    # Chunk
    chunks = split_into_chunks(cleaned)

    # Embeddings
    embeddings = generate_embeddings(chunks)

    # Vector DB
    index = create_faiss_index(embeddings)

    # Answer
    answer = answer_question(
        question,
        index,
        chunks
    )

    return answer