
# Exercise 22: RAG with Source Citations

from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


# STEP 1: Initialize the embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


# STEP 2: Create a sample document
# This time, we include source and page metadata.
documents = [
    Document(
        page_content="Machine learning allows computers to learn from data.",
        metadata={
            "source": "machine_learning.pdf",
            "page": 3
        }
    ),
    Document(
        page_content="Python is a popular programming language.",
        metadata={
            "source": "python_notes.pdf",
            "page": 5
        }
    ),
    Document(
        page_content="RAG retrieves relevant documents to provide context to LLMs.",
        metadata={
            "source": "rag_guide.pdf",
            "page": 7
        }
    )
]


# STEP 3: Store documents in a NEW Chroma database
# We use a separate directory to protect our original database.
vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    persist_directory="./chroma_citations_db"
)

print("Documents stored successfully!")


# STEP 4: Create a retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 2}
)


# STEP 5: Initialize the local LLM
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# STEP 6: Create the prompt template
prompt = ChatPromptTemplate.from_template(
    """
    Answer the question using ONLY the provided context.

    If the answer is not present in the context,
    say that you don't know.

    Context:
    {context}

    Question:
    {question}
    """
)


# STEP 7: Format documents with source citations
def format_docs(docs):
    return "\n\n".join(
        f"Source: {doc.metadata.get('source', 'Unknown')}\n"
        f"Page: {doc.metadata.get('page', 'Unknown')}\n"
        f"Content: {doc.page_content}"
        for doc in docs
    )


# STEP 8: Build the RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)


# STEP 9: Ask a question
question = "How do computers learn from data?"


# STEP 10: Retrieve documents separately for displaying citations
retrieved_docs = retriever.invoke(question)


# STEP 11: Generate the answer
response = rag_chain.invoke(question)


# STEP 12: Display the answer and its sources
print("\nQuestion:", question)
print("\nAnswer:", response)

print("\nSources:")

for doc in retrieved_docs:
    print("Source:", doc.metadata.get("source", "Unknown"))
    print("Page:", doc.metadata.get("page", "Unknown"))
    print("Content:", doc.page_content)
    print("----------------")
