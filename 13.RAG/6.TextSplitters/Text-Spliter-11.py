'''
Program 5 — Chunk Overlap With CharacterTextSplitter
'''

from langchain_text_splitters import CharacterTextSplitter

#=========================================================================
# Original text
#=========================================================================
text = 'AAA|BBB|CCC|DDD'

# =====================================================================
# Create splitter
# =====================================================================

splitter = CharacterTextSplitter(
    separator='|',
    chunk_size = 7,
    chunk_overlap = 3
)

'''
Step1: job of separator
AAA
BBB
CCC
DDD

step2: merging as per chunk size and overlap size

AAA--- less than chunk size so it will merge with next BBB
while merging it will add separator and after adding separator size should be less than or equal to
chunk size , if it exceeds chunk size merge can not be done

AAA|BBB

Now for next overlap comes into picture of size 3 

BBB from previous and merge with next word same as above 

BBB|CCC

so on 

CCC|DDD

'''




# ===============================================================================
# split text
# ===============================================================================

chunks = splitter.split_text(text)

#====================================================================
# Display results
#====================================================================

for index,chunk in enumerate(chunks,start=1):
    print(f"\nChunk {index}: {chunk}")