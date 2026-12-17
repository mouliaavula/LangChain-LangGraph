'''
Program -5 Add more documents to an existing collection
Goal: Understand add_documents()
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

embeddings= OpenAIEmbeddings(
    model='text-embedding-3-small'
)

# Create empty vector store 
vector_store = Chroma(
    collection_name = 'day4_add_documents',
    embedding_function = embeddings
)


# First set of documents

documents1 = [
    Document(
        page_content = 'Python is a programming language.',
        metadata = {'category':'Programming'}
    ),
    Document(
        page_content = 'Java supports object oriented programming.',
        metadata = {'category':'Programming'}
    )
]

vector_store.add_documents(
    documents = documents1,
    ids = ['doc_1', 'doc_2']
)

print('After first addition')
print(len(vector_store.get()['ids']))

# Second set of documents 

documents2 = [
    Document(
        page_content = 'Machine learning is a branch of AI',
        metadata ={'category':'Artificial Intelligence'}
    )
]

vector_store.add_documents(
    documents = documents2,
    ids = ['doc_3']
)

print("\nAfter second addition")
print(len(vector_store.get()['ids']))

