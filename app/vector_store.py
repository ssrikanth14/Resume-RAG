import faiss
import numpy as np


def create_faiss_index(embeddings):
    """
    Create a FAISS index from embedding vectors.

    Args:
        embeddings (numpy.ndarray): Embedding vectors.

    Returns:
        faiss.IndexFlatL2: FAISS index.
    """

    # FAISS expects float32
    embeddings = np.array(embeddings).astype("float32")

    # Number of dimensions
    dimension = embeddings.shape[1]

    # Create index
    index = faiss.IndexFlatL2(dimension)

    # Add vectors
    index.add(embeddings)

    return index
def search_index(index, query_embedding, top_k=3):
    """
    Search the FAISS index for the most similar vectors.

    Args:
        index: FAISS index
        query_embedding: Embedding of the user's question
        top_k: Number of results to return

    Returns:
        distances, indices
    """

    query_embedding = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    return distances, indices