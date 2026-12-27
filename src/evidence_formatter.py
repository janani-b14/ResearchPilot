
from pathlib import Path

def format_evidence(results):
    """Format retrieved passages with clean source references."""

    formatted_results = []

    for number, result in enumerate(results, start=1):
        filename = Path(result["source"]).name

        evidence = {
            "evidence_id": number,
            "paper": filename,
            "page": result["page"],
            "passage": result["text"],
            "citation": f"[{filename}, p. {result['page']}]",
            "distance": result["distance"]
        }

        formatted_results.append(evidence)

    return formatted_results
