
def filter_by_distance(results, max_distance):
    """Separate results using a calibrated maximum L2 distance."""

    if max_distance < 0:
        raise ValueError("Distance threshold cannot be negative")

    relevant = []
    rejected = []

    for result in results:
        if result["distance"] <= max_distance:
            relevant.append(result)
        else:
            rejected.append(result)

    return relevant, rejected
