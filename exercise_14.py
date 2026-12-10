from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

texts = [
    "LangChain helps developers build LLM applications.",
    "Python is a programming language.",
    "RAG retrieves relevant information from documents."
]

vectors = embeddings.embed_documents(texts)
print(vectors)
print("Number of vectors:", len(vectors))
print("Dimensions of first vector:", len(vectors[1]))