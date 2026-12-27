
from pathlib import Path
import faiss
import numpy as np

from src.retriever import retrieve_relevant_chunks
from src.answer_generator import generate_answer


def compare_papers(
    question, model, index, metadata, client,
    chunks_per_paper=3
):
    sources = sorted(set(item["source"] for item in metadata))

    if len(sources) < 2:
        return "Upload at least two research papers to compare."

    evidence = []

    for source in sources:
        positions = [
            i for i, item in enumerate(metadata)
            if item["source"] == source
        ]

        paper_metadata = [metadata[i] for i in positions]

        vectors = np.vstack([
            index.reconstruct(i) for i in positions
        ]).astype("float32")

        paper_index = faiss.IndexFlatL2(index.d)
        paper_index.add(vectors)

        results = retrieve_relevant_chunks(
            question, model, paper_index,
            paper_metadata, top_k=chunks_per_paper
        )

        for item in results:
            evidence.append({
                "paper": Path(source).name,
                "page": item["page"],
                "passage": item["text"]
            })

    prompt_question = f"""
Compare the supplied research papers.

Question: {question}

For each paper, explain its main contribution.
Then discuss similarities and differences where supported.

Use only the supplied evidence.
Cite factual claims as (filename, p. N).
Do not invent methodological details.
If evidence does not support a comparison, say so.
"""

    return generate_answer(prompt_question, evidence, client)
