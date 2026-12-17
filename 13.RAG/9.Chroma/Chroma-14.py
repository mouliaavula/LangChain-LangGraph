'''
Program 1 : Chroma similarity search using k
Goal: Understand how chroma retrieves relevant documents
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()
embeddings = OpenAIEmbeddings(
    model = 'text-embedding-3-small'
)

documents = [
    Document(
        page_content = "Python is used in AI and data science.",
        metadata = {"course":"Python"}
    ),
    
    Document(
        page_content = "Java is used for enterprise applications.",
        metadata = {"course":"Java"}
    ),
    
    Document(
        page_content = "SQL is used for relational databases.",
        metadata = {"course":"SQL"}
    ),
    Document(
        page_content = "AWS is used for cloud computing.",
        metadata = {"course":"AWS"}
    )    
]

vector_store = Chroma.from_documents(
    documents = documents,
    embedding = embeddings,
    collection_name = "day5_similarity_search"
)

query = "Which technology is used for AI development"

results = vector_store.similarity_search(
    query = query,
    k = 2
)
print(type(results))
print(results)

print("Query:",query)
print("\nSearch results:")

for index,doc in enumerate(results,start=1):
    print(f"\nResult {index}")
    print("Content:",doc.page_content)
    print("Metadata:",doc.metadata)
