'''
Program 1 - Chroma similarity search using k
Goal: 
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
        page_content="Python is used in AI and data science.",
        metadata={"course": "Python"}
    ),
    Document(
        page_content="Java is used for enterprise applications.",
        metadata={"course": "Java"}
    ),
    Document(
        page_content="SQL manages relational databases.",
        metadata={"course": "SQL"}
    ),
    Document(
        page_content="LangChain helps build LLM applications.",
        metadata={"course": "LangChain"}
    ),
    Document(
        page_content="AWS provides cloud computing services.",
        metadata={"course": "AWS"}
    )
]

vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    collection_name="day5_similarity_search"
)

query = "Which technology is used for AI development?"

results = vector_store.similarity_search(
    query=query,
    k=2
)

print("Query:", query)

print("\nSearch Results:")

for index, doc in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)