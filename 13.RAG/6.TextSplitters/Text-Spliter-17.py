'''
Program 3 — Understanding Custom Separator Priority
'''
from langchain_text_splitters import RecursiveCharacterTextSplitter

#============================================================================
#original text
#============================================================================

text = 'AAA|BBB|CCC|DDD'

#============================================================================
# Create splitter
#============================================================================

splitter = RecursiveCharacterTextSplitter(
    separators =['|',''],
    chunk_size = 7,
    chunk_overlap=0,
    keep_separator = False
)

'''
AAA ,BBB, CCC, DDD
AAA|BBB
CCC|DDD
'''

chunks = splitter.split_text(text)
print('Total chunks :', chunks)

for index,chunk in enumerate(chunks,start=1):
    print(f'Chunk {index}: {chunk}'
          f' | Length : {len(chunk)}')
