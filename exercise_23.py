
# Exercise 23: Building a PDF-Based RAG Pipeline

# Import required libraries
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


# --------------------------------------------------
# 1. LOAD THE PDF
# --------------------------------------------------

loader = PyPDFLoader("sample.pdf")

documents = loader.load()

print("Total pages:", len(documents))


# --------------------------------------------------
# 2. SPLIT PDF INTO SMALLER CHUNKS
# --------------------------------------------------

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=30
)

chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))


# --------------------------------------------------
# 3. CREATE EMBEDDINGS
# --------------------------------------------------

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


# --------------------------------------------------
# 4. STORE CHUNKS IN CHROMA VECTOR DATABASE
# --------------------------------------------------

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./mindvault_pdf_db"
)

print("PDF chunks stored successfully!")


# --------------------------------------------------
# 5. CREATE A RETRIEVER
# --------------------------------------------------

retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)


# --------------------------------------------------
# 6. INITIALIZE THE LOCAL LLM
# --------------------------------------------------

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# --------------------------------------------------
# 7. CREATE THE PROMPT TEMPLATE
# --------------------------------------------------

prompt = ChatPromptTemplate.from_template(
    """
    Answer the question using ONLY the given context.

    If the answer is not present in the context,
    say that you don't know.

    Context:
    {context}

    Question:
    {question}
    """
)


# --------------------------------------------------
# 8. FORMAT RETRIEVED DOCUMENTS
# --------------------------------------------------

def format_docs(docs):

    return "\n\n".join(
        f"Source: {doc.metadata['source']}\n"
        f"Page: {doc.metadata['page']}\n"
        f"Content: {doc.page_content}"
        for doc in docs
    )


# --------------------------------------------------
# 9. BUILD THE RAG CHAIN
# --------------------------------------------------

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)


# --------------------------------------------------
# 10. ASK A QUESTION
# --------------------------------------------------

question = "What exact words appear at the beginning of the PDF?"

response = rag_chain.invoke(question)

print("\nQuestion:", question)
print("\nAnswer:", response)


# --------------------------------------------------
# 11. DISPLAY SOURCE CITATIONS
# --------------------------------------------------

retrieved_docs = retriever.invoke(question)

print("\nSources:")

for doc in retrieved_docs:

    print("Source:", doc.metadata["source"])

    # Convert zero-based page index to human-readable page number
    print("Page:", doc.metadata["page"] + 1)

    print("----------------")
