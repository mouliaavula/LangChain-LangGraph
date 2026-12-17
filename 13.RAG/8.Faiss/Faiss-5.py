'''FAISS internal components
Inspect the native index, docstore and index-to-document-ID mapping.
OpenAI API required.
'''
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
load_dotenv()
documents = [
    Document(
        page_content="Python supports automation.",
        metadata={"course": "Python"}
    ),
    Document(
        page_content="Java supports enterprise apps.",
        metadata={"course": "Java"}
    ),
    Document(
        page_content="LangChain supports LLM apps.",
        metadata={"course": "AI"}
    )
]
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)
vector_store = FAISS.from_documents(
    documents=documents,
    embedding=embeddings
)
print("FAISS Index Type:")
print(type(vector_store.index).__name__)
print("\nTotal Indexed Vectors:")
print(vector_store.index.ntotal)
print("\nVector Dimensions:")
print(vector_store.index.d)
print("\nDocument Store Type:")
print(type(vector_store.docstore).__name__)
print("\nIndex Position to Document Mapping")
for position, doc_id in (
    vector_store.index_to_docstore_id.items()):
    document = vector_store.docstore.search(
        doc_id
    )
    print("\nFAISS Position:", position)
    print("Document ID:", doc_id)
    print("Text:", document.page_content)
    print("Metadata:", document.metadata)
'''    
Expected result
FAISS Index Type: IndexFlatL2
Total Indexed Vectors: 3 | Vector Dimensions: 1536
Document Store Type: InMemoryDocstore
Each position maps to a generated document ID, text and metadata.
Learning conclusion: Generated IDs can differ between executions. This inspection is
useful for teaching and debugging.
'''