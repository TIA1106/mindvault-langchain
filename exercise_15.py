
# 1. Import the required classes

# Document lets us create documents containing text and metadata.
from langchain_core.documents import Document

# Chroma is our vector database.
from langchain_chroma import Chroma

# OllamaEmbeddings converts text into numerical vectors.
from langchain_ollama import OllamaEmbeddings


# 2. Create our documents

# Each Document contains actual text (page_content)
# and additional information (metadata).

documents = [
    Document(
        page_content="Machine learning allows computers to learn from data.",
        metadata={"topic": "ML"}
    ),
    Document(
        page_content="Python is a popular programming language.",
        metadata={"topic": "Python"}
    ),
    Document(
        page_content="RAG retrieves relevant documents for LLMs.",
        metadata={"topic": "RAG"}
    )
]


# 3. Initialize the embedding model

# This model converts text into numerical vectors.
# We are using a local Ollama model, so no paid API is needed.

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


# 4. Store documents in Chroma

# from_documents() takes our documents,
# converts their text into embeddings,
# and stores the documents, vectors and metadata.

# persist_directory saves the database on our computer
# inside a folder called chroma_db.

vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

print("Documents stored successfully!")


# 5. Search for relevant documents

# similarity_search() searches the stored documents
# and returns the most relevant matches.

# k=2 means return the top 2 matching documents.

results = vector_store.similarity_search(
    "How do computers learn from data?",
    k=2
)


# 6. Display the search results

# Loop through every retrieved document.
for doc in results:

    # Print the actual text of the retrieved document.
    print(doc.page_content)

    # Print its metadata.
    print(doc.metadata)

    print("----------------")


# 7. Load the existing saved database

# Chroma() connects to the database already saved
# inside the chroma_db folder.

# embedding_function tells Chroma which embedding model
# to use when converting new search queries into vectors.

loaded_vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)


# 8. Search the loaded database

# We are searching the database after connecting to it.
# k=1 means return only the top matching document.

results = loaded_vector_store.similarity_search(
    "How do computers learn?",
    k=1
)


# 9. Print the first matching document

# results[0] means the first result.
# page_content gives us its actual text.

print(results[0].page_content)
