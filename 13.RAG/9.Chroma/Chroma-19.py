'''
Program 5 — Update an Existing Document
Goal: Understand how to modify an existing record using its ID.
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
    collection_name="day5_update_demo",
    embedding_function=embeddings
)

# Add original document
vector_store.add_documents(
    documents=[
        Document(
            page_content="Python course covers basic syntax.",
            metadata={"course": "Python"}
        )
    ],
    ids=["python_101"]
)

print("BEFORE UPDATE")

record = vector_store.get(
    ids=["python_101"]
)
#print(type(record)) # dict
#print(record)

print(record["documents"][0])
print(record["metadatas"][0])

# Create updated document
updated_document = Document(
    page_content=(
        "Python course covers syntax, "
        "OOP, automation and AI basics."
    ),
    metadata={
        "course": "Python",
        "version": "Updated"
    }
)

# Update existing record
vector_store.update_document(
    document_id="python_101",
    document=updated_document
)

print("\nAFTER UPDATE")

record = vector_store.get(
    ids=["python_101"]
)

print(record["documents"][0])
print(record["metadatas"][0])

print("\nTotal Records:")
print(vector_store._collection.count())
