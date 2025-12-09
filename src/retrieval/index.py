"""Simple Chroma DB wrapper for embeddings and retrieval."""
import chromadb
from chromadb.utils import embedding_functions
import os

client = None
collection = None

def init_chroma(persist_directory='data/embeddings'):
    global client, collection
    client = chromadb.PersistentClient(path=persist_directory)
    # use default embedding function (we store vectors directly)
    try:
        collection = client.create_collection(name='welfare_corpus')
    except Exception:
        collection = client.get_collection('welfare_corpus')
    return collection

def add_documents(ids, texts, metadatas, embeddings):
    global collection
    if collection is None:
        init_chroma()
    collection.add(
        ids=ids,
        documents=texts,
        metadatas=metadatas,
        embeddings=embeddings
    )
