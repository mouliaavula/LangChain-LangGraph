'''
Program 2 — Store Multiple Vector Records in a Python
List
Requirement: Create three LangChain Documents and organise their IDs, text, metadata and sample
vectors.
API key required: No.
'''

from langchain_core.documents import Document

# Create documents
documents = [
    Document(
        page_content= 'Python is used for automation',
        metadata = {
            'course':'Python'
        }
    ),
    
    Document(
        page_content = 'Java is used for enterprise apps',
        metadata = {
            'course':'java'
        }
    ),
    
    Document(
        page_content= 'Langchain helps to build ai app',
        metadata={
            'course':'AI'
        }
    )
]

# Create sample vectors
vectors = [
    [0.1,0.2,0.3],
    [0.4,0.5,0.6],
    [0.7,0.8,0.9]
]

# Create records
records = []

for index, (document,vector) in enumerate(zip(documents,vectors),start=1):
    record = {
        'id':f'doc_{index}',
        'text':document.page_content,
        'metadata':document.metadata,
        'embedding':vector
    }
    records.append(record)

# Display records 

print('Total records:',len(records))
for rec in records:
    print('\nID:',rec['id'])
    print('Text:',rec['text'])
    print('Metadata:',rec['metadata'])
    print('Dimensions:',len(rec['embedding']))
  
'''   
Expected output
Total Records: 3
ID: doc_1
Text: Python is used for automation.
Metadata: {'course': 'Python'}
Dimensions: 3
ID: doc_2
Text: Java is used in enterprise apps.
Metadata: {'course': 'Java'}
Dimensions: 3
ID: doc_3
Text: LangChain helps build AI apps.
Metadata: {'course': 'AI'}
Dimensions: 3
Learning conclusion: A Python list organises records but has no specialised vector index.
'''