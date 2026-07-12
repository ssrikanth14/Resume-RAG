from app.core.embeddings import generate_embeddings
from app.core.vector_store import search_index
from app.llm.prompts import create_prompt
from app.llm.gemini_client import generate_response


def answer_question(question, index, chunks):
    """
    Answer a question using the Resume RAG pipeline.
    """

    # Generate embedding for the question
    query_embedding = generate_embeddings([question])[0]

    # Search similar chunks
    _, indices = search_index(index, query_embedding, top_k=3)

    # Retrieve matching chunks
    retrieved_chunks = [chunks[i] for i in indices[0]]

    # Merge retrieved chunks
    context = "\n\n".join(retrieved_chunks)

    # Create prompt
    prompt = create_prompt(context, question)

    # Generate answer
    answer = generate_response(prompt)

    return answer