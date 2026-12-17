'''
First similarity search
Store four course descriptions and retrieve two relevant documents.
OpenAI API required.
'''

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
load_dotenv()
documents = [
    Document(
        page_content=(
            "Python is useful for automation "
            "and data science."
        ),
        metadata={"course": "Python"}
    ),
    Document(
        page_content=(
            "Java is useful for enterprise "
            "software development."
        ),
        metadata={"course": "Java"}
    ),
    Document(
        page_content=(
            "LangChain helps developers build "
            "LLM applications and AI assistants."
        ),
        metadata={"course": "LangChain"}
    ),
    Document(
        page_content=(
            "AWS provides cloud computing "
            "services and infrastructure."
        ),
        metadata={"course": "AWS"}
    )
]
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vector_store = FAISS.from_documents(
    documents=documents,
    embedding=embeddings
)
query = (
    "Which technology helps developers "
    "create AI assistants using LLMs?"
)
results = vector_store.similarity_search(
    query,
    k=2
)
print("User Question:")
print(query)
print("\nRetrieved Documents:")
print(len(results))
for index, document in enumerate(
    results,
    start=1
):
    print(f"\nRESULT {index}")
    print("Text:", document.page_content)
    print("Metadata:", document.metadata)
'''
Expected result
Retrieved Documents: 2
LangChain is a likely strong match for the AI assistant enquiry.
The exact ranking depends on the embedding model.
Learning conclusion: similarity_search() embeds the query internally, searches FAISS
and returns Document objects. k=2 requests up to two results
'''