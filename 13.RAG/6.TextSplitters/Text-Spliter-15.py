'''
Program 1 — First RecursiveCharacterTextSplitter Program
---------------------------------------------------------
Goal: Prove that recursive splitting can divide text even when there are no spaces 
or paragraph boundaries.
'''
from langchain_text_splitters import RecursiveCharacterTextSplitter

#=================================================================
# Original text
#=================================================================
text = 'ABCDEFGHIJKL'

#=================================================================
# Create splitter
#=================================================================

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 5,
    chunk_overlap = 0
)

#=================================================================
# split text 
#=================================================================

chunks = splitter.split_text(text)

#=================================================================
# Display results
#=================================================================

print('original text:', text)
print('total chunks :',len(chunks))
print('return type:', type(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f'chunk {index}: {chunk}'
    f' | length: {len(chunk)}')

