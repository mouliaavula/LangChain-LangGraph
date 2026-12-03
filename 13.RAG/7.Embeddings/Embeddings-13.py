'''
Program 2 - Query vs document vectors
compare thr python return structures of thr two methods
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

question ='What is Python'

docs = ['Python is a language', 'Java is language']

embed = OpenAIEmbeddings(model='text-embedding-3-small')

query_vector = embed.embed_query(question)
docs_vector = embed.embed_documents(docs)

print('query vector type:',type(query_vector))
print('query vector length:', len(query_vector))
print('docs vectors type :', type(docs_vector))
print('docs vectors length :', len(docs_vector))
print(type(docs_vector[0]),len(docs_vector[0]))

'''
Expected: Query: list of 1536 floats. Documents: list containing 2 vectors (each 1536 floats).

'''
