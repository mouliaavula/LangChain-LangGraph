'''
Program 4 — Persistent Chroma: Save and Reopen Data
Friends, this is one of today's most important demonstrations.
Goal: Prove that Chroma can preserve documents and embeddings after restarting the Python application.

We will create two separate Python files.
Program 4A — Create and Store Documents
Save as day5_create_persistent_store.py.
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
    collection_name="persistent_courses",
    embedding_function=embeddings,
    persist_directory="./day5_chroma_db"
)

documents = [
    Document(
        page_content="Python is used for AI development.",
        metadata={"course": "Python"}
    ),
    Document(
        page_content="LangChain is used for LLM applications.",
        metadata={"course": "LangChain"}
    ),
    Document(
        page_content="SQL is used for relational databases.",
        metadata={"course": "SQL"}
    )
]

vector_store.add_documents(
    documents=documents,
    ids=[
        "python_101",
        "langchain_102",
        "sql_103"
    ]
)

print("Documents stored successfully.")

print(
    "Total Records:",
    vector_store._collection.count()
)