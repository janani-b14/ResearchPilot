
import sys
sys.path.insert(0, "src")

from chunker import create_chunks


def test_chunking():

    sample_pages = [
        {
            "page": 1,
            "text": "A" * 1500
        }
    ]

    chunks = create_chunks(
        sample_pages,
        chunk_size=1000,
        overlap=200
    )

    assert len(chunks) == 2

    assert chunks[0]["page"] == 1
    assert chunks[1]["page"] == 1

    assert chunks[0]["chunk_id"] == 1
    assert chunks[1]["chunk_id"] == 2

    assert chunks[0]["text"][-200:] == chunks[1]["text"][:200]

    print("All chunking tests passed!")


if __name__ == "__main__":
    test_chunking()
