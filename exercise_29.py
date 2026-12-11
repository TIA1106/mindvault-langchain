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
    where={"source": r"pdfs\sample.pdf"}
)

print(results["ids"][0])

updated_doc = Document(
    page_content="This is an updated version of the original PDF chunk.",
    metadata={"source": r"pdfs\sample.pdf", "page": 0}
)

vector_store.update_documents(
    ids=[results["ids"][0]],
    documents=[updated_doc]
)

print("Document updated successfully!")