'''
Euclidean vs cosine
By default chroma db uses the squared euclidean distance L2 metric
To use cosine similarity , we have to specify the distance metric while creating the collection
'''
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

# Step 1: Create Embedding Model

embeddings = OpenAIEmbeddings(
    model = 'text-embedding-3-small'
)


# Step 2:Prepare course Documents
documents = [
    Document(
        page_content = 'Python is widely used in AI and Data science',
        metadata = {'course':'Python'}
    ),
    Document(
        page_content = 'Java is popular for enterprise applications.',
        metadata = {'course':'Java'}
    ),
    Document(
        page_content = 'SQL used for relational databases.',
        metadata = {'course':'SQL'}
    ),
    Document(
        page_content= 'Langchain helps developers to build LLM applications.',
        metadata ={'course':'Langchain'}
    ),
    Document(
        page_content = 'Machine learning allows computers to learn from data.',
        metadata = {'course':'Machine Learning'}
    )
]

# Step 3: Create Vector Store

vector_store = Chroma.from_documents(
    documents = documents,
    embedding = embeddings,
    collection_name = 'day4_course_search'
)

# Step 4: Take user input
question = input(
    'Enter your question:'
).strip()


if not question:
    question = 'Which technology is used in AI development'

# Step 5:Perform basic similarity search
results = vector_store.similarity_search_with_score(
    query = question,
    k=2
)

print('\nResults with Euclidean similarity:')
print(results)

vector_store1 = Chroma.from_documents(
    documents = documents,
    embedding = embeddings,
    collection_name = 'day4_corse_search',
    collection_configuration={
        'hnsw':{'space':'cosine'}
    }
)

results1 = vector_store.similarity_search_with_score(
    query = question,
    k=2
)

print('\nResults with cosine similarity:')

print(results1)