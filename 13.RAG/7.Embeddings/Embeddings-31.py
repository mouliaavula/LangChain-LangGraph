'''Program 7 — First Real LangChain In-Memory Vector
Store
Requirement: Create documents, split them, generate embeddings, store them and search for related
content.
API key required: Yes.
'''
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)
from langchain_openai import OpenAIEmbeddings
from langchain_core.vectorstores import (
    InMemoryVectorStore
)
# STEP 1 — LOAD ENVIRONMENT
load_dotenv()
# STEP 2 — CREATE DOCUMENTS
documents = [
    Document(
        page_content=(
            "Python is a popular programming language. "
            "It is used for automation, data analysis "
            "and artificial intelligence."
        ),
        metadata={
            "source": "python.txt",
            "course": "Python"
        }
    ),
    Document(
        page_content=(
            "Java is an object-oriented programming language. "
            "It is widely used in enterprise applications "
            "and backend development."
        ),
        metadata={
            "source": "java.txt",
            "course": "Java"
        }
    ),
    Document(
        page_content=(
            "LangChain helps developers build applications "
            "using large language models. "
            "It supports document retrieval, tools "
            "and AI application workflows."
        ),
        metadata={
            "source": "langchain.txt",
            "course": "Generative AI"
        }
    )
]
# STEP 3 — SPLIT DOCUMENTS
splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=15
)
chunks = splitter.split_documents(documents)
# STEP 4 — CREATE EMBEDDING MODEL
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)
# STEP 5 — CREATE VECTOR STORE
vector_store = InMemoryVectorStore(
    embedding=embeddings
)
# STEP 6 — STORE DOCUMENT CHUNKS
vector_store.add_documents(
    documents=chunks
)
# STEP 7 — USER QUESTION
query = (
    "Which technology helps developers "
    "build applications using LLMs?"
)
# STEP 8 — SIMILARITY SEARCH
results = vector_store.similarity_search(
    query,
    k=2
)
# STEP 9 — DISPLAY RESULTS
print("Source Documents:", len(documents))
print("Document Chunks:", len(chunks))
print("Retrieved Documents:", len(results))
for index, document in enumerate(
    results,
    start=1
):
    print(f"\nRESULT {index}")
    print("Text:", document.page_content)
    print("Metadata:", document.metadata)
'''    
Expected output
Source Documents: 3
Document Chunks: [actual count]
Retrieved Documents: 2
RESULT 1
Text: [retrieved document text]
Metadata: {'source': '...', 'course': '...'}
RESULT 2
Text: [retrieved document text]
Metadata: {'source': '...', 'course': '...'}
Learning conclusion: add_documents() generates document embeddings through the supplied
model; similarity_search() generates the query embedding. Results are Document objects, not
AI-generated answers. In-memory storage is not automatically persistent
'''