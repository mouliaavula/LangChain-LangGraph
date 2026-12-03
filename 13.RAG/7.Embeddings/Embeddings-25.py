'''
Program 1  Understanding vector record

Requirement: Create a LangChain Document and associate it with an illustrative embedding and ID.
API key required: No.
'''
from langchain_core.documents import Document

#1 Create document 

document  =  Document(
    page_content= 'Python is a programming language',
    metadata = {
        'source':'python.txt',
        'course':'Python'
    }
)

# Create sample embedding
vector = [0.12,-0.35,0.78]

# Create record 

record = {
    'id':'doc_001',
    'text':document.page_content,
    'metadata':document.metadata,
    'embedding':vector
}

# Display information
print('ID:',record['id'])
print('Text:',record['text'])
print('Metadata:',record['metadata'])
print('Embedding:', record['embedding'])
print('Dimension:', len(record["embedding"]))

'''
ID: doc_001
Text: Python is a programming language.
Metadata: {'source': 'python.txt', 'course': 'Python'}
Embedding: [0.12, -0.35, 0.78]
Dimensions: 3
Learning conclusion: A dictionary is a conceptual vector record, not a vector database. Sample
vectors are illustrative.
'''