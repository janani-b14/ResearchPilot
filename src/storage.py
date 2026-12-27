
import json
from pathlib import Path
import faiss


def save_index(index, metadata, storage_dir="storage"):
    """Save the FAISS index and metadata to disk."""

    storage_path = Path(storage_dir)
    storage_path.mkdir(parents=True, exist_ok=True)

    faiss.write_index(index, str(storage_path / "research.index"))

    with open(storage_path / "metadata.json", "w", encoding="utf-8") as file:
        json.dump(metadata, file, ensure_ascii=False, indent=4)


def load_index(storage_dir="storage"):
    """Load the saved FAISS index and metadata."""

    storage_path = Path(storage_dir)

    index_path = storage_path / "research.index"
    metadata_path = storage_path / "metadata.json"

    if not index_path.exists() or not metadata_path.exists():
        raise FileNotFoundError("Saved research index or metadata not found")

    index = faiss.read_index(str(index_path))

    with open(metadata_path, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    if index.ntotal != len(metadata):
        raise ValueError("Index and metadata counts do not match")

    return index, metadata
