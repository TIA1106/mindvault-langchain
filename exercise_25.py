from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

embeddings=OllamaEmbeddings(model="nomic-embed-text")

vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./mindvault_multi_pdf_db"
)

print("Database loaded successfully!")
print("Documents:", vector_store._collection.count())

# Create a retriever from the loaded database
retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

# Search the database
question = "How many pages is sample2.pdf?"

retrieved_docs = retriever.invoke(question)

# Display retrieved documents
for doc in retrieved_docs:
    print("\nSource:", doc.metadata["source"])
    print("Page:", doc.metadata["page"] + 1)
    print("Content:", doc.page_content)
    print("----------------")