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

results = vector_store._collection.get(
    where={"source": "mindvault_notes"}
)

print(results)
print(results["ids"])

vector_store.delete(
    ids=["56626440-0e4e-422b-a7ca-e1adb9137471"]
)

print("Document deleted!")
print("Total documents:", vector_store._collection.count())