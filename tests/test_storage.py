
import numpy as np
import faiss

from src.storage import save_index, load_index


def test_storage(tmp_path):
    embeddings = np.array(
        [[0.1, 0.2, 0.3], [0.4, 0.5, 0.6]],
        dtype="float32"
    )

    index = faiss.IndexFlatL2(3)
    index.add(embeddings)

    metadata = [
        {"source": "paper1.pdf", "page": 1},
        {"source": "paper2.pdf", "page": 2}
    ]

    save_index(index, metadata, tmp_path)

    loaded_index, loaded_metadata = load_index(tmp_path)

    assert loaded_index.ntotal == 2
    assert len(loaded_metadata) == 2
    assert loaded_metadata[0]["source"] == "paper1.pdf"

    print("Storage test passed!")
