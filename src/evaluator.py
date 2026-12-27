
def precision_at_k(retrieved_ids, relevant_ids, k=5):
    """Calculate the proportion of relevant results in the top k."""

    if k <= 0:
        raise ValueError("k must be positive")

    if not relevant_ids:
        raise ValueError("Relevant IDs cannot be empty")

    top_results = retrieved_ids[:k]

    if not top_results:
        return 0.0

    relevant_count = sum(
        1 for chunk_id in top_results
        if chunk_id in relevant_ids
    )

    return relevant_count / len(top_results)
