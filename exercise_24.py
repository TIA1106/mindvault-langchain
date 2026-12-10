
# Exercise 24: Building a RAG Pipeline with Multiple PDFs

# Import required libraries
from glob import glob

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


# --------------------------------------------------
# 1. FIND ALL PDF FILES
# --------------------------------------------------

pdf_files = glob("pdfs/*.pdf")

print("PDF files found:", pdf_files)


# --------------------------------------------------
# 2. LOAD ALL PDF DOCUMENTS
# --------------------------------------------------

documents = []

for pdf in pdf_files:
    loader = PyPDFLoader(pdf)
    documents.extend(loader.load())

print("Total pages loaded:", len(documents))


# --------------------------------------------------
# 3. SPLIT DOCUMENTS INTO CHUNKS
# --------------------------------------------------

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=30
)

chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))


# --------------------------------------------------
# 4. CREATE EMBEDDINGS
# --------------------------------------------------

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


# --------------------------------------------------
# 5. STORE CHUNKS IN CHROMA
# --------------------------------------------------

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./mindvault_multi_pdf_db"
)

print("All PDF chunks stored successfully!")


# --------------------------------------------------
# 6. CREATE A RETRIEVER
# --------------------------------------------------

retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)


# --------------------------------------------------
# 7. INITIALIZE THE LLM
# --------------------------------------------------

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# --------------------------------------------------
# 8. CREATE THE PROMPT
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
# 9. FORMAT RETRIEVED DOCUMENTS
# --------------------------------------------------

def format_docs(docs):
    return "\n\n".join(
        f"Source: {doc.metadata['source']}\n"
        f"Page: {doc.metadata['page']}\n"
        f"Content: {doc.page_content}"
        for doc in docs
    )


# --------------------------------------------------
# 10. BUILD THE RAG CHAIN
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
# 11. ASK A QUESTION
# --------------------------------------------------

question = "What does the PDF say about the number of pages?"

response = rag_chain.invoke(question)

print("\nQuestion:", question)
print("\nAnswer:", response)


# --------------------------------------------------
# 12. DISPLAY SOURCE CITATIONS
# --------------------------------------------------

retrieved_docs = retriever.invoke(question)

print("\nSources:")

for doc in retrieved_docs:
    print("Source:", doc.metadata["source"])
    print("Page:", doc.metadata["page"] + 1)
    print("----------------")
