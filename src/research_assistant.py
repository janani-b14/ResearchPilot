
from src.retriever import retrieve_relevant_chunks
from src.relevance_filter import filter_by_distance
from src.evidence_formatter import format_evidence
from src.answer_generator import generate_answer

DEFAULT_THRESHOLD = 1.0


def search_papers(query, model, index, metadata, top_k=5):
    results = retrieve_relevant_chunks(
        query, model, index, metadata, top_k
    )

    relevant, rejected = filter_by_distance(
        results, DEFAULT_THRESHOLD
    )

    return relevant


def ask_researchpilot(query, model, index, metadata, client, top_k=5):
    results = search_papers(
        query, model, index, metadata, top_k
    )

    if not results:
        return "I couldn't find relevant evidence in the uploaded research papers."

    evidence = format_evidence(results)

    answer = generate_answer(
        query=query,
        evidence=evidence,
        client=client
    )

    return answer
