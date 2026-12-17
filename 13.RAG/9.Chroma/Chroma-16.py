'''
Program 3 — Metadata Filtering and Document Content Filtering
Goal: Search only selected records using metadata and stored document text.
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

documents = [
    Document(
        page_content="Python basics include variables and loops.",
        metadata={
            "course": "Python",
            "level": "Beginner"
        }
    ),
    Document(
        page_content="Python advanced topics include decorators.",
        metadata={
            "course": "Python",
            "level": "Advanced"
        }
    ),
    Document(
        page_content="Java basics include classes and objects.",
        metadata={
            "course": "Java",
            "level": "Beginner"
        }
    ),
    Document(
        page_content="LangChain is used for LLM applications.",
        metadata={
            "course": "LangChain",
            "level": "Advanced"
        }
    )
]

vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    collection_name="day5_filter_demo"
)

# Search without filter
results1 = vector_store.similarity_search(
    query="Explain programming basics",
    k=4
)

print("WITHOUT FILTER")

for doc in results1:
    print(doc.page_content)

# Search with metadata filter
results2 = vector_store.similarity_search(
    query="Explain programming basics",
    k=4,
    filter={"level": "Beginner"}
)

print("\nWITH BEGINNER FILTER")

for doc in results2:
    print(doc.page_content)

# Search using document text filter
results3 = vector_store.similarity_search(
    query="Explain programming",
    k=4,
    where_document={
        "$contains": "Python"
    }
)

print("\nDOCUMENT CONTENT FILTER")

for doc in results3:
    print(doc.page_content)