'''
FAISS from documents
Create LangChain Document objects and build a FAISS store.
OpenAI API required.
'''

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

documents = [
    Document(
        page_content = (
            "Python is used for automation, "
            "web development and data science."
        ),
        metadata = {
            'source':'python_course.txt',
            'course':'Python'
        }
    ),
    
    Document (
        page_content = (
            'Java is used for enterprise '
            'applications and backend development'
        ),
        metadata = {
            'source':'java_course.txt',
            'course':'Java'
        }
    ),
    
    Document(
        page_content = (
            'Langchain helps developers to build'
            'applications powered by LLMs.'
        ),
        metadata = {
            'source':'ai_course.txt',
            'course':'Generative AI'
        }
    )
]

embeddings = OpenAIEmbeddings(
    model= 'text-embedding-3-small'
)

vector_store = FAISS.from_documents(
    documents = documents,
    embedding = embeddings
)

print("Total documents :",len(documents))
print("Total Indexed vectors:", vector_store.index.ntotal)
print('Vector Dimensions:', vector_store.index.d)



for position in range(vector_store.index.ntotal):
    doc_id = (
        vector_store.index_to_docstore_id[position]
    )
    stored_doc = vector_store.docstore.search(
        doc_id
    )
    print(f"\nDocument {position + 1}")
    print("Text:", stored_doc.page_content)
    print("Metadata:", stored_doc.metadata)
'''    
Expected result
Total Documents: 3 | Total Indexed Vectors: 3
Vector Dimensions: 1536
Documents: Python, Java, Generative AI (with source metadata).
Learning conclusion: from_documents() uses page_content for embedding generation
and preserves document metadata.
'''