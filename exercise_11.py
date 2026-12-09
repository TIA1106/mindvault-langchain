from langchain_core.documents import Document
doc=Document(
    page_content="LangChain helps developers build LLM applications.",
    metadata={"source": "langchain_notes.pdf", "page": 3}
)
print(doc)
print(doc.page_content)
print(doc.metadata)

from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader("sample.pdf")

docs=loader.load()
print(docs)
print("break")
print(docs[0].page_content)
print(docs[0].metadata)

for doc in docs:
    print("Page:", doc.metadata["page"])
    print(doc.page_content)
    print("-------------------")
    
print("Total pages:", len(docs))