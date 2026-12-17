'''
Program 4B — Reopen the Existing Collection
Close the first Python process.
Now save the following as day5_reopen_persistent_store.py.
'''
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

# Reconnect to existing persistent collection
vector_store = Chroma(
    collection_name="persistent_courses",
    embedding_function=embeddings,
    persist_directory="./day5_chroma_db"
)

print("Existing Documents:")
print("-------------------")

records = vector_store.get()

for doc_id, text in zip(
    records["ids"],
    records["documents"]
):
    print(doc_id, ":", text)

print("\nTotal Records:")
print(vector_store._collection.count())

query = "Which technology helps build AI applications?"

results = vector_store.similarity_search(
    query=query,
    k=2
)

print("\nSearch Results:")

for doc in results:
    print(doc.page_content)