'''
Program 2 — Similarity Search with Distance Scores
Goal: Understand similarity_search_with_score() and the difference between a Document object and a (Document, score) tuple.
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
        page_content="Python is used for AI development."
    ),
    Document(
        page_content="Machine learning is a branch of AI."
    ),
    Document(
        page_content="Java is used for enterprise software."
    ),
    Document(
        page_content="SQL is used for database management."
    )
]

vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    collection_name="day5_distance_scores"
)

query = "Which technology is useful for artificial intelligence?"

results = vector_store.similarity_search_with_score(
    query=query,
    k=3
)

for index, (doc, score) in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Content:", doc.page_content)
    print("Distance:", round(score, 4))