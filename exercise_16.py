from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)
loaded_vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

print("Existing database loaded successfully!")

results = loaded_vector_store.similarity_search(
    "How do computers learn from data?",
    k=2
)

for doc in results:
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)
    print("----------------")