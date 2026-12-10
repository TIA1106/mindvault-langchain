from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Initialize the same embedding model used when storing documents.
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Connect to the previously saved Chroma database.
loaded_vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# Convert the vector store into a retriever.
retriever = loaded_vector_store.as_retriever(
    search_kwargs={"k": 2}
)

results = retriever.invoke("How do computers learn?")

for doc in results:
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)
    print("----------------")