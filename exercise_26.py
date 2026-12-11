from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

# Initialize embeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load existing database
vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./mindvault_multi_pdf_db"
)

print("Database loaded!")

retriever = vector_store.as_retriever(
    search_kwargs={
        "k": 3,
        "filter": {"source": r"pdfs\sample.pdf"}
    }
)

question = "Sample PDF"

retrieved_docs = retriever.invoke(question)

for doc in retrieved_docs:
    print("Source:", doc.metadata["source"])
    print("Page:", doc.metadata["page"] + 1)
    print("Content:", doc.page_content)
    print("----------------")