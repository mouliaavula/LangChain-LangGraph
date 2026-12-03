'''
Program 3 — The Most Important Limitation: Missing Separator
'''

from langchain_text_splitters import CharacterTextSplitter

#==========================================================================
# Original text
#==========================================================================

text = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

#==========================================================================
# Create Splitter
#==========================================================================

splitter = CharacterTextSplitter(
    separator='\n\n',
    chunk_size = 5,
    chunk_overlap = 0
)

#===========================================================================
# Split text
#===========================================================================
chunks = splitter.split_text(text)

#=============================================================================
# Display results
#=============================================================================

print('\nOriginal text:',text)
print('\noriginal length:',len(text))
print('\nTotal chunks:',len(chunks))

for index , chunk in enumerate (chunks,start=1):
    print(f"Chunk {index}:{chunk}")
    print(f"\nLength: {len(chunk)}")
    
    
'''
In original text default separator i.e \n\n\ is missed so it is considered as single chunk
Very Important Conclusion: CharacterTextSplitter is separator-based, not a strict fixed-width slicing algorithm.
'''
    