'''
Create a vector store from strings using FAISS.from_texts()
'''
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings 
from langchain_community.vectorstores import FAISS

load_dotenv()

texts = [
    "Python is a popular programming language.",
    "Java is used for enterprise applications.",
    "Langchain helps developers build AI application."
]

embeddings = OpenAIEmbeddings(model='text-embedding-3-small')

vector_store = FAISS.from_texts(
    texts = texts,
    embedding = embeddings
)
print("Vector Store Type")
print(type(vector_store))
print("\n Total Indexed Vectors:")
print(len(texts))
print("\n Total Indexed  Vectors:")
print(vector_store.index.ntotal)
print("\n Vector Dimensions:")
print(vector_store.index.d)

'''
Expected result
Total Input Texts: 3 | Total Indexed Vectors: 3
Vector Dimensions: 1536
Type: langchain_community.vectorstores.faiss.FAISS
Learning conclusion: The integration calls the supplied embedding model internally.
No separate embed_documents() call is needed.
'''