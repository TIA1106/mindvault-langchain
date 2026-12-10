from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Initialize embeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Load existing database
vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# Search and retrieve documents with scores lower score more similar acc to chroma 
results = vector_store.similarity_search_with_score(
    "How do computers learn from data?",
    k=2
)

# Display documents and their scores
for doc, score in results:
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)
    print("Score:", score)
    print("----------------")