
import os

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

CHROMA_PATH = os.path.join(BASE_DIR, "chroma_db")


def get_embeddings():
    return OllamaEmbeddings(model="nomic-embed-text")


def get_vector_store():
    return Chroma(
        collection_name="mindvault",
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_PATH
    )


def add_documents(documents):
    """Add documents without duplicating previously uploaded content."""

    vector_store = get_vector_store()

    # Create a stable ID for every chunk.
    document_ids = []

    for document in documents:
        file_hash = document.metadata["file_hash"]
        chunk_index = document.metadata["chunk_index"]

        document_id = f"{file_hash}_{chunk_index}"
        document_ids.append(document_id)

    # Existing IDs are updated, not duplicated.
    vector_store.add_documents(
        documents=documents,
        ids=document_ids
    )

    return len(documents)
