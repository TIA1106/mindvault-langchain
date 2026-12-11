from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

# Initialize embeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector_store=Chroma(
    embedding_function=embeddings,
    persist_directory="./mindvault_multi_pdf_db"
)

documents=[
    Document(
    page_content="MindVault is a personal knowledge assistant powered by RAG.",
    metadata={"source": "mindvault_notes"}
    )
    ]

vector_store.add_documents(documents)

print("Total documents:", vector_store._collection.count())