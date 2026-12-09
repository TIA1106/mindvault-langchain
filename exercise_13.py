from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

doc = Document(
    page_content="""
    LangChain helps developers build LLM applications.
    It supports document loading and text splitting.
    Embeddings convert text into numerical vectors.
    Vector databases store these vectors.
    RAG retrieves relevant information for LLMs.
    """,
    metadata={"source": "langchain_notes.pdf", "page": 1}
)

splitter=RecursiveCharacterTextSplitter(chunk_size=100,
                                        chunk_overlap=20,)

chunks=splitter.split_documents([doc])

for x in chunks:
    print(x.page_content)
    print(x.metadata)