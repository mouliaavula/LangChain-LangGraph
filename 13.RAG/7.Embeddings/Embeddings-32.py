'''
similarity  search
'''

from regex import F

from langchain_openai import OpenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore

texts = [
    'Python is easy to learn programming language',
    'Python programming is very easy to learn',
    'Learning python programming is very simple',
    'Python is widely used in Artificial Intelligence',
    'Python support web application development',
    'Java supports multithreading'
]

embed = OpenAIEmbeddings(model='text-embedding-3-small')
vector_store = InMemoryVectorStore.from_texts(texts,embed)

query = 'Tell me about python programming'

print('Similarity Search')

results = vector_store.similarity_search(
    query,
    k = 3
)

for doc in results:
    print (doc.page_content)
    
    
print('MMR Search')

results = vector_store.max_marginal_relevance_search(
    query,
    k=3,
    fetch_k=6,
    lambda_mult=0.5
)
for doc in results:
    print (doc.page_content)    
    
    
'''    
o/p:
Similarity Search
Learning python programming is very simple
Python is easy to learn programming language
Python programming is very easy to learn
MMR Search
Learning python programming is very simple
Python support web application development
Python is widely used in Artificial Intelligence
'''
    
    