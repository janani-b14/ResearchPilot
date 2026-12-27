
from src.relevance_filter import filter_by_distance


def test_filter_by_distance():
    results = [
        {"text": "Relevant passage", "distance": 0.3},
        {"text": "Weak passage", "distance": 1.5},
        {"text": "Another relevant passage", "distance": 0.6}
    ]

    relevant, rejected = filter_by_distance(
        results,
        max_distance=0.8
    )

    assert len(relevant) == 2
    assert len(rejected) == 1
    assert rejected[0]["text"] == "Weak passage"

    print("Relevance filter test passed!")


if __name__ == "__main__":
    test_filter_by_distance()
