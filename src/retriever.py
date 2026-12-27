from src.embedder import generate_query_embedding
from src.vector_store import search_vector_store


def retrieve_relevant_chunks(query, model, index, metadata, top_k=5):
    """Retrieve the most relevant document passages for a question."""

    if len(metadata) != index.ntotal:
        raise ValueError(
            "Metadata count does not match vector index size"
        )

    # Step 1: Convert the user's question into an embedding
    query_embedding = generate_query_embedding(query, model)

    # Step 2: Search FAISS for the closest vectors
    distances, indices = search_vector_store(
        index,
        query_embedding,
        top_k
    )

    # Step 3: Use the returned indices to find the original passages
    results = []

    for distance, idx in zip(distances, indices):
        result = metadata[int(idx)].copy()
        result["distance"] = float(distance)
        results.append(result)

    return results
