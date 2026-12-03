'''
Program 3  Embedding Document objects
Extract page_content for embedding continue to access the original metadata

'''
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document

load_dotenv()

embed = OpenAIEmbeddings(model='text-embedding-3-small')

documents = [
    Document(
        page_content='Python is easy to learn',
        metadata={
            'source':'python.txt',
            'course':'Python'
        }
    ),
    
    Document(
        page_content='Java supports OOPs',
        metadata={
            'source':'java.txt',
            'course':'Java'
        }
    ),
    
    Document(
        page_content='Langchain builds LLM applications',
        metadata ={
            'source':'langchain.txt',
            'course':'Langchain'
        }
    )
]

# list comprehessoin 

texts = [document.page_content for document in documents]
vectors = embed.embed_documents(texts)
for doc , vector in zip(documents,vectors):
    print('Page content:', doc.page_content)
    print('metadata:', doc.metadata)
    print('length :', len(vector))
    print('first five:', vector[:5])
    print('=================================')
    
'''
Expected: Each source text and metadata dictionary appears with a 1536-dimensional vector.
'''    

