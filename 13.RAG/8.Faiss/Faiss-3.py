'''
Store course descriptions, metadata, and explicit document ids
'''
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

texts = [
    "Python is used for automation and data analysis.",
    "Java is used for enterprise software development.",
    "Langchain is used to build LLM applications"
]

metadata = [
    {
        'course':'Python',
        'source':'python.txt'
    },
    {
        'course':'Java',
        'source':'java.txt'
    },
    {
        'course':'Generative AI',
        'source':'langchain.txt'
    }
]

ids = [
    "python_001",
    'java_001',
    'ai_001'
]

embeddings = OpenAIEmbeddings(
    model='text-embedding-3-small'
)

vector_store = FAISS.from_texts(
    texts = texts,
    embedding = embeddings,
    metadatas= metadata,
    ids = ids
)

print("Total Indexed Vectors:")
print(vector_store.index.ntotal)

for position in  range (vector_store.index.ntotal):
    document_id =(
        vector_store.index_to_docstore_id[position]
    )
    document = vector_store.docstore.search(document_id)
    print("\nFAISS position :",position)
    print("Document ID:",document_id)
    print("Text:",document.page_content)
    print("Metadata:",document.metadata)

'''
Expected result
Total Indexed Vectors: 3
Position 0: python_001 | Python | python.txt
Position 1: java_001 | Java | java.txt
Position 2: ai_001 | Generative AI | langchain.txt
Learning conclusion: The metadatas and ids lists correspond to the input texts. The
original text and metadata are retrieved using the ID mapping.
'''