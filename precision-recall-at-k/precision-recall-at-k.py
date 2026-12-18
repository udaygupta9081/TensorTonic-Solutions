def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    if k <= 0 or not relevant:
        return [0.0, 0.0]
    top_k_recommended = recommended[:k]
    relevant_set = set(relevant)
    hits = sum(1 for item in top_k_recommended if item in relevant_set)
    precision = hits / k
    recall = hits / len(relevant_set)
    return [float(precision), float(recall)]

    pass