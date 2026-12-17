'''
Program 6 — Delete Documents and Verify Deletion
Goal: Understand how to remove unwanted records.
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vector_store = Chroma(
    collection_name="day5_delete_demo",
    embedding_function=embeddings
)

documents = [
    Document(
        page_content="Python is used for AI.",
        metadata={"course": "Python"}
    ),
    Document(
        page_content="Java is used for enterprise software.",
        metadata={"course": "Java"}
    ),
    Document(
        page_content="SQL is used for databases.",
        metadata={"course": "SQL"}
    )
]

vector_store.add_documents(
    documents=documents,
    ids=["doc_1", "doc_2", "doc_3"]
)

print("BEFORE DELETION")

print(
    "Total Records:",
    vector_store._collection.count()
)

# Delete Java document
vector_store.delete(
    ids=["doc_2"]
)

print("\nAFTER DELETION")

print(
    "Total Records:",
    vector_store._collection.count()
)

# Verify deleted record
record = vector_store.get(
    ids=["doc_2"]
)

print("\nDeleted Record Search:")
print(record["ids"])

# Display remaining records
remaining = vector_store.get()

print("\nRemaining IDs:")
print(remaining["ids"])