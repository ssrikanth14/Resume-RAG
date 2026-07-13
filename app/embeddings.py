from sentence_transformers import SentenceTransformer
from app.config import Config
# Load the model only once
model = SentenceTransformer(Config.EMBEDDING_MODEL)

def generate_embeddings(text_chunks):
    """
    Generate embeddings for a list of text chunks.
    """

    embeddings = model.encode(text_chunks)

    return embeddings