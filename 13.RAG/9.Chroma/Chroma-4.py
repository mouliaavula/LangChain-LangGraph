'''
Program - 4 Store Documents with Custom ID's
Goal: Understand why document ID's are useful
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
        page_content = 'Python is easy to learn.',
        metadata = {
            'course':'Python'
        }
    ), 
    Document(
        page_content = 'Java supports multithreading.',
        metadata = {'course': 'Java'}
    ),
    Document(
        page_content = 'SQL is used to manage relational data.',
        metadata = {'course':'SQL'}
    )
]

# Define unique IDs 
ids = [
    'python_101',
    'java_102',
    'sql_103'
]

vector_store = Chroma.from_documents(
    documents = documents,
    embedding = embeddings,
    ids = ids,
    collection_name = 'day4_custom_ids'
)


# Fetch one record by its ID

record = vector_store.get(ids=['java_102'])
print('Record ID:',record['ids'])
print('\nDocument:', record['documents'])
print('\nMetadata:', record['metadatas'])


'''
Very important: IDs must be unique within the collection for separate records. Reusing an ID in an update/upsert operation can affect an existing record instead of creating a completely independent one.

'''