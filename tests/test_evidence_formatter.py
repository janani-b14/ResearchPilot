
import sys
sys.path.insert(0, ".")

from src.evidence_formatter import format_evidence


def test_format_evidence():
    sample_results = [
        {
            "source": "sample_paper.pdf",
            "page": 5,
            "text": "Self-attention helps process relationships.",
            "distance": 0.35
        }
    ]

    formatted = format_evidence(sample_results)

    assert len(formatted) == 1
    assert formatted[0]["evidence_id"] == 1
    assert formatted[0]["page"] == 5
    assert formatted[0]["citation"] == "[sample_paper.pdf, p. 5]"

    print("Evidence formatter test passed!")


if __name__ == "__main__":
    test_format_evidence()