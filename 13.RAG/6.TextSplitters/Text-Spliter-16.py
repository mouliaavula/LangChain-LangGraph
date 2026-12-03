'''
Program 2 — CharacterTextSplitter vs RecursiveCharacterTextSplitter
'''
from  langchain_text_splitters import (CharacterTextSplitter, RecursiveCharacterTextSplitter)
#==============================================================
# original text
#==============================================================

text = 'ABCDEFGHIJKL'

#==============================================================
# Create splitter
#==============================================================




# ========================================
# APPROACH 1 — CHARACTER TEXT SPLITTER
# ========================================



splitter1 = CharacterTextSplitter(
    separator='\n\n',
    chunk_size = 5,
    chunk_overlap = 0
)

chunks1 = splitter1.split_text(text)


# ========================================
# APPROACH 2 — RECURSIVE TEXT SPLITTER
# ========================================

splitter2 = RecursiveCharacterTextSplitter(
    chunk_size=5,
    chunk_overlap = 0
)

'''
Default separator is separators=['\n\n','\n',' ','']

Here original text did not have separator '\n\n' so character splitter will treat as 
single piece but in case of recursive character text splitter we have  3 default splitters 
['\n\n','\n',' ','']

in original text there in no first separator so it will check for second separator ie '\n'
in fact there is no second separator in original text so it will check for next separator 
' ' but there is no  space also in text so it will check for last separator '' i,e split character by 
character so out is 

A,B,C,D,E,F,G,H,I,J,K,L

it will take first piece and check for chunk size if first  piece size is less than chunk size then
it will merge with next piece until it reaches chunk size
ABCDE
FGHIJ
KL

'''


chunks2 = splitter2.split_text(text)

# ========================================
# Display results
# ========================================

print('\n Character text splitter')
print("=============================================")
print('Total chunks: ', len(chunks1))
print('chunks:', chunks1)


print('Recursive text splitter')
print('=====================================================')
print('Total chunks:', len(chunks2))
print('chunks:', chunks2)

