
from pathlib import Path

from src.pdf_reader import extract_pages
from src.chunker import create_chunks
from src.embedder import load_model, generate_embeddings
from src.vector_store import create_vector_store


def process_pdfs(pdf_paths):
    """Extract, chunk, embed and index multiple PDF papers."""

    all_chunks = []
    metadata = []

    for pdf_path in pdf_paths:
        pages = extract_pages(pdf_path)
        chunks = create_chunks(pages)

        for chunk in chunks:
            all_chunks.append(chunk)

            metadata.append({
                "source": Path(pdf_path).name,
                "page": chunk["page"],
                "chunk_id": chunk["chunk_id"],
                "text": chunk["text"]
            })

    if not all_chunks:
        raise ValueError("No text could be extracted from the PDFs")

    model = load_model()

    texts = [chunk["text"] for chunk in all_chunks]
    embeddings = generate_embeddings(texts, model)

    index = create_vector_store(embeddings)

    return model, index, metadata
