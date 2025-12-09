"""Query helpers for retrieving top-k passages."""
from .index import init_chroma
def retrieve(query_embedding, top_k=6):
    col = init_chroma()
    results = col.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=['documents','metadatas','distances']
    )
    return results
