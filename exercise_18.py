
# Exercise 18: Maximum Marginal Relevance (MMR) Retriever

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Step 1: Initialize the embedding model
# It converts text into numerical vectors.
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Step 2: Load our existing Chroma database
# This connects to the database created in Exercise 15.
vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# Step 3: Create an MMR retriever
retriever = vector_store.as_retriever(
    search_type="mmr",  # Use Maximum Marginal Relevance

    search_kwargs={
        "k": 2,          # Return 2 final documents

        "fetch_k": 5,    # First retrieve 5 candidate documents

        # Controls the balance between relevance and diversity.
        # 1.0 = Prioritize relevance
        # 0.0 = Prioritize diversity
        # 0.5 = Balance both
        "lambda_mult": 0.5
    }
)

print("MMR retriever created!")

# Step 4: Send a query to the retriever
results = retriever.invoke(
    "Tell me about machine learning and related technologies."
)

# Step 5: Display the retrieved documents
for doc in results:
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)
    print("----------------")
