'''
Program 7 — Understanding split_documents() and Metadata
'''

from importlib import metadata

from langchain_core.documents import Document
from langchain_text_splitters import CharacterTextSplitter

# ========================================================================
# Create Document
# ========================================================================

document = Document(
    page_content='AAA|BBB|CCC|DDD',
    metadata={
        'source':'company_policy.txt',
        'department':'HR'
    }
) 

#===============================================================
# Create splitter
#===============================================================

splitter = CharacterTextSplitter(
    separator='|',
    chunk_size = 7,
    chunk_overlap =0
)

#==========================================================================
#Split document
#==========================================================================

chunks = splitter.split_documents([document])
for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}")
    print("Content:",chunk.page_content)
    print("Metadata: ",chunk.metadata)
    print("Type:", type(chunk).__name__)
    
    
    '''
    Remember:
split_text() returns strings.
split_documents() returns Document objects

    '''