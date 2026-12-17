'''
Program - 7 First Chroma Semantic Search application
Goal: Create a small interactive document -search application
'''
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

# Step1 : Create Embedding Model
embeddings = OpenAIEmbeddings(
    model = 'text-embedding-3-small'
)

# Step2 : Prepare Course Documents
documents = [
    Document(
        page_content = 'Python is widely used in AI and data science.',
        metadata = {'course':'Python'}
    ),
    Document(
        page_content = 'Java is popular fot enterprise applications.',
        metadata = {'course':'Java'}
    ),
    Document(
        page_content = 'SQL is used for relational databases.',
        metadata = {'course':'SQL'}
    ),
    Document(
        page_content = 'Langchain helps developers to build LLM applications.',
        metadata = {'course':'Langchain'}
    ),
    Document(
        page_content = 'Machine learning allows computers learn from data.',
        metadata = {'course':'Machine Learning'}
    )
]

# Step 3: Create Vector Store 
vector_store = Chroma.from_documents(
    documents = documents,
    embedding = embeddings,
    collection_name = 'day4_course_search'
)

# Step 4: Take User Input
question = input(
    'Enter your question:'
).strip()

if not question:
    question = 'Which technology is used in AI development?'

# Step 5: Perform basic similarity search

results = vector_store.similarity_search(
    query = question,
    k = 2
)

# Step 6: Display Search Results
print("\nRelevant Documents:")
print("-------------------")

for index, doc in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Content:", doc.page_content)
    print("Course:", doc.metadata.get("course"))