'''
Program 3 — Generate Real Embeddings and Prepare
Vector Records
Requirement: Generate embeddings using OpenAI, preserve metadata and create records.
API key required: Yes.
'''
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings

# Load configuration 
load_dotenv()

# Create documents
documents = [
    Document(
        page_content= 'Python is used for automation',
        metadata={
            'source':'python.txt',
            'course':'python'
        }
    ),
    
    Document(
        page_content='Java is used for enterprise app',
        metadata={
            'source':'java.txt',
            'course':'Java'
        }
    ),
    
    Document(
        page_content= 'Langchain is used to build AI applications',
        metadata= {
            'source':'langchain.txt',
            'course':'AI'
        }
    )
]

# CREATE EMBEDDING MODEL
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)
# EXTRACT TEXT
texts = [
    document.page_content
    for document in documents
]
# GENERATE EMBEDDINGS
vectors = embeddings.embed_documents(texts)
# VALIDATE RESULTS
if len(documents) != len(vectors):
    raise ValueError("Document/vector count mismatch")

# BUILD RECORDS
records = []
for index, (document, vector) in enumerate(
    zip(documents, vectors),
    start=1
):
    records.append({
        "id": f"doc_{index}",
        "text": document.page_content,
        "metadata": document.metadata.copy(),
        "embedding": vector
    })
# DISPLAY SUMMARY
print("Total Documents:", len(documents))
print("Total Vectors:", len(vectors))
print("Total Records:", len(records))
for record in records:
    print("\nID:", record["id"])
    print("Text:", record["text"])
    print("Metadata:", record["metadata"])
    print(
        "Dimensions:",
        len(record["embedding"])
    )
    
'''    
Expected output
Total Documents: 3
Total Vectors: 3
Total Records: 3
ID: doc_1
Text: Python is used for automation.
Metadata: {'source': 'python.txt', 'course': 'Python'}
Dimensions: 1536
ID: doc_2
Text: Java is used in enterprise software.
Metadata: {'source': 'java.txt', 'course': 'Java'}
Dimensions: 1536
ID: doc_3
Text: LangChain helps build AI applications.
Metadata: {'source': 'langchain.txt', 'course': 'AI'}
Dimensions: 1536
Learning conclusion: Real embeddings are generated with text-embedding-3-small (default 1,536
dimensions). Text, IDs and metadata remain associated separately.
'''