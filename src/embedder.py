
import numpy as np
from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"


def load_model():
    """Load the sentence-transformer embedding model."""
    model = SentenceTransformer(MODEL_NAME)
    return model


def generate_embeddings(texts, model):
    """Convert a list of text passages into numerical vectors."""
    if not texts:
        raise ValueError("Text list cannot be empty")

    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        convert_to_numpy=True
    )

    return np.asarray(embeddings, dtype="float32")


def generate_query_embedding(query, model):
    """Convert a search query into a numerical vector."""
    if not query.strip():
        raise ValueError("Query cannot be empty")

    return generate_embeddings([query], model)
