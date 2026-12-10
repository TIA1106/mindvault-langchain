
# Exercise 19: Metadata Filtering in Chroma

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Step 1: Initialize the embedding model
# It converts text into numerical vectors.
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Step 2: Load our existing Chroma database
vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

print("Chroma database loaded successfully!")

# Step 3: Search using metadata filtering
# Only documents with topic = "ML" will be retrieved.
results = vector_store.similarity_search(
    "How do computers learn?",
    k=2,
    filter={"topic": "ML"}
)

# Step 4: Display the retrieved documents
for doc in results:
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)
    print("----------------")

