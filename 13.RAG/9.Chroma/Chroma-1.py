from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

# Load API Key 
load_dotenv()

# Create Embedding model 
embeddings = OpenAIEmbeddings(model='text-embedding-3-small')

# Prepare text data
texts = [
    'Python is programming language',
    'Java is an object oriented programming language',
    'Langchain is a framework to build LLM Applications '
]

#print(texts)

# Create Chroma Vector Store 
vector_store= Chroma.from_texts(
    texts=texts,
    embedding= embeddings,
    collection_name= 'day1_first_store'
)

# Retrieve stored records
records = vector_store.get()

#print(records)

# Display information
print('Vector store type:',type(vector_store))
print('\nCollection name:', vector_store._collection.name)
print('\nTotal Documents:',len(records['ids']))
print('\nStored Documents:')

for text in records['documents']:
    print(text)

