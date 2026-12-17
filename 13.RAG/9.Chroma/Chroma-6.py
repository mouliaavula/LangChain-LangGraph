'''
Program - 6 Inspect Stored Embeddings
Goal: Prove that chroma stores more than only thr original text . 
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
        page_content = 'Python is useful for data science.',
        metadata = {'topic':'Python'}
    )
]

vector_store = Chroma.from_documents(
    documents = documents,
    embedding = embeddings,
    ids = ['python_1'],
    collection_name = 'day4_inspect_embedding'
)

# Fetch text, metadata and embeddings

records = vector_store.get(
    ids = ['python_1'],
    include = [
        'documents',
        'metadatas',
        'embeddings'
    ]
)

#print(records)
print("Document ID:", records['ids'][0])

print('\noriginal text:', records['documents'][0])

print("\nMetadata:",records['metadatas'][0])

# Extract Stored embeddings

vector = records['embeddings'][0]

print('\nEmbedding Dimensions:',len(vector))
print('\nFirst 5 values:',vector[:5])
