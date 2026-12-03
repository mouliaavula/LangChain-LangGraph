'''
Program 6 — keep_separator: False vs True
'''

from langchain_text_splitters import CharacterTextSplitter

# =====================================================================
# Original text
# =====================================================================

text = 'AAA|BBB|CCCC'

#=======================================================================
# Create text split
#=======================================================================
splitter = CharacterTextSplitter(
    separator = '|',
    chunk_size = 3,
    chunk_overlap =0,
    keep_separator=False
)

#============================================================================
# split text
#============================================================================

chunks1 = splitter.split_text(text)

print("without keeping separator")

for chunk in chunks1:
    print(repr(chunk))
    
print("\n")    
print("with keeping separator")    



splitter2 = CharacterTextSplitter(
    separator = '|',
    chunk_size = 3,
    chunk_overlap =0,
    keep_separator=True
)

#============================================================================
# split text
#============================================================================

chunks2 = splitter2.split_text(text)
for chunk in chunks2:
    print(repr(chunk))


print("\n")
print("keep separator at end example 1")

splitter3 = CharacterTextSplitter(
    separator = '|',
    chunk_size=3,
    chunk_overlap=0,
    keep_separator='end'
)

chunks3 =splitter3.split_text(text)
for chunk in chunks3:
    print(repr(chunk))
    
    
'''
Note :  chunk_size=3 you can not see any difference so try below
'''


print("\n")
print("keep separator at end example 2")

splitter4 = CharacterTextSplitter(
    separator = '|',
    chunk_size=4,
    chunk_overlap=0,
    keep_separator='end'
)

chunks3 =splitter4.split_text(text)
for chunk in chunks3:
    print(repr(chunk))

'''
Important: keep_separator=False does not mean every separator always disappears from final text. 
Separators may be reinserted when smaller pieces are merged.    
'''

        