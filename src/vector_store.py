
import faiss
import numpy as np

def create_vector_store(embeddings):
    """Create a FAISS index and store document embeddings."""

    embeddings = np.asarray(embeddings, dtype="float32")

    if embeddings.ndim != 2 or embeddings.shape[0] == 0:
        raise ValueError("Embeddings must be a non-empty 2D array")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    return index

def search_vector_store(index, query_embedding, top_k=5):
    """Find the nearest document vectors to a query vector."""

    if index.ntotal == 0:
        raise ValueError("Vector store is empty")

    if top_k <= 0:
        raise ValueError("top_k must be positive")

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    ).reshape(1, -1)

    if query_embedding.shape[1] != index.d:
        raise ValueError("Query embedding dimension does not match index")

    top_k = min(top_k, index.ntotal)

    distances, indices = index.search(query_embedding, top_k)

    return distances[0], indices[0]