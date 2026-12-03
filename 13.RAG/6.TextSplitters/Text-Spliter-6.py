'''
Program 1 — First CharacterTextSplitter Program
'''
from langchain_text_splitters import (
    CharacterTextSplitter
)

#=========================================================================================
# Original Text
#=========================================================================================

text = "AAA|BBB|CCC|DDD"

#=========================================================================================
# Create text splitter
#=========================================================================================

splitter = CharacterTextSplitter(separator='|',chunk_size=7,chunk_overlap=0 )

'''
step1: job of separator='|'
AAA
BBB
CCC
DDD

step2: merging as per chunk size and chunk overlap configuration. 
Note : if any merge operation to meet chunk size then it will add separator 
and that is also counted for chunk size

AAA is less than chunk size so it will do merge 
AAA|BBB--note if BBBB are there then merge can not be done as AAA|BBBB =8 increase chunk size so 
this case it will consider only AAA 

similarly CCC|DDD

'''

#=========================================================================================
# Split text
#=========================================================================================

chunks =  splitter.split_text(text)

#=========================================================================================
# Display Results
#=========================================================================================

print("\nOriginal text: ", text)
print("\nTotal chunks: ", len(chunks))
print("\nType chunks: ", type(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(
        f"Chunk {index}: {chunk} "
        f" | Length :{len(chunk)} "
        f" | Type of chunk:{type(chunk)}")





