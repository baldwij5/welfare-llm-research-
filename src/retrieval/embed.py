"""Embedding utilities (local/HF or remote)."""
from sentence_transformers import SentenceTransformer

model = None

def load_embedding_model(name='all-MiniLM-L6-v2'):
    global model
    if model is None:
        model = SentenceTransformer(name)
    return model

def embed_texts(texts):
    m = load_embedding_model()
    return m.encode(texts, show_progress_bar=False)
