"""Evaluation helpers: basic precision/recall scaffolding for retrieval."""
def precision_at_k(retrieved, relevant_set, k):
    retrieved_k = retrieved[:k]
    return sum(1 for r in retrieved_k if r in relevant_set) / k
