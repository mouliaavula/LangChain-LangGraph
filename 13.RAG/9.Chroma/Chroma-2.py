'''
Program-2 Creating chroma using constructor and add_texts()

Goal: Understand difference between creating a collection and adding text records
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

embeddings = OpenAIEmbeddings(
    model='text-embedding-3-small'
)

# Creating an empty chroma collection
vector_store = Chroma(
    collection_name = 'day1_add_texts',
    embedding_function = embeddings
)


# vector_store.get() returns dict type
print('Type of get method:', type(vector_store.get())) # dict type

# Check empty collection 
print('Before adding:')
print(len(vector_store.get()['ids']))

# Add text records 
ids = vector_store.add_texts(
    texts = [
        'Python supports object - oriented programming',
        'Java is a platform independent through the JVM',
        'Machine learning allows systems to learn patterns from data'
    ]
)

print('Generated IDs:')
print(ids)
print('\nAfter adding :')
print(len(vector_store.get()['ids']))
