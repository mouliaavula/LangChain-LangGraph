'''
Program 7 — Complete mini embedding pipeline
Connect source Documents, text splitting, embeddings, validation and record preparation.
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

documents =[
    Document(
        page_content = 'Python is used for AI Automation',
        metadata ={
            'source':'python_course.txt'
        }
    ),
    Document(
        page_content='Langchain helps to build AI applications',
        metadata ={
            'source':'langchain_course.txt'
        }
    )
]

splitter = RecursiveCharacterTextSplitter(
    chunk_size=60,chunk_overlap=10
)

embeddings = OpenAIEmbeddings(model='text-embedding-3-small')

chunks = splitter.split_documents(documents)

texts = [chunk.page_content for chunk in chunks]

vectors = embeddings.embed_documents(texts)

if len(vectors) != len(chunks):
    raise ValueError('Chunk count and Embedding count differ')

records = [
    {'chunk_id':i, 'text':chunk.page_content,'metadata':chunk.metadata.copy(),
     'embedding':vector} for i , (chunk,vector) in enumerate(zip(chunks,vectors),1)
]

print('Number of documents:',len(documents))
print('Number of chunks :',len(chunks))
print('Number of vectors :', len(vectors))
print('Number of records :',len(records))

for r in records:
    print(r['chunk_id'],r['metadata'],len(r['embedding']))
    
'''
Expected: Total documents, chunks, embeddings, records and dimensions are displayed.
'''
    