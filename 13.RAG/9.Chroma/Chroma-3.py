'''
Program - 3 Store Langchain Document Objects
Goal: Understand Document , page_content, metadata  and from_documents()
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

embeddings = OpenAIEmbeddings(
    model = 'text-embedding-3-small',
)

# Creating Langchain Documents
documents = [
    Document(
        page_content = 'Python is widely used for AI development',
        metadata = {
            'source':'python_notes.txt',
            'course':'Python'
        }
    ),
    
    Document(
        page_content = 'Java is commonly used for enterprise applications',
        metadata = {
            'source':'java_notes.txt',
            'course':'java'
        }
    ),
    Document(
        page_content = 'Langchain helps developers to build LLM applications',
        metadata = {
            'source':'langchain_notes.txt',
            'course':'Langchain'
        }
    )
]

# Creating Chroma Vector Store

vector_store = Chroma.from_documents(
    documents = documents,
    embedding = embeddings,
    collection_name = 'day1_documents'
)

# Retrieve records
records = vector_store.get()
print('Total records:', len(records['ids']))

print('\nStored  Documents and Metadata:')

for text, metadata in zip(records['documents'],records['metadatas']):
    print('\nDocument :',text)
    print('Metadata:',metadata)

