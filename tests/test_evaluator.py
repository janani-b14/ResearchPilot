
from src.evaluator import precision_at_k


def test_precision_at_k():
    retrieved = [1, 2, 3, 4, 5]
    relevant = {1, 3, 5}

    score = precision_at_k(retrieved, relevant, k=5)

    assert score == 0.6

    print("Evaluator test passed!")


if __name__ == "__main__":
    test_precision_at_k()
