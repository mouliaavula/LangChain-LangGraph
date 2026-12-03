'''
Program 6 keep text + metadata +vector together
create simply in memory records without using any vector database
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document

embed = OpenAIEmbeddings(model='text-embedding-3-small')

documents = [
 Document(page_content="Python is easy.",
 metadata={"source": "python.txt"}),
 Document(page_content="Java is used in business.",
 metadata={"source": "java.txt"})
]
vectors = embed.embed_documents(
 [doc.page_content for doc in documents]
)
records = [
 {"text": doc.page_content,
 "metadata": doc.metadata.copy(), "embedding": vector}
 for doc, vector in zip(documents, vectors)
]
for record in records:
 print(record["text"], record["metadata"],
 len(record["embedding"]))