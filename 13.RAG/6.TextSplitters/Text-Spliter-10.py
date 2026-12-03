'''
Program 4 — Splitting Using a Space Separator
'''

from langchain_text_splitters import CharacterTextSplitter

# ===============================================================
# Original text
# ===============================================================

text = 'Apple Banana Mango Orange'

#==============================================================
# Create text splitter
#==============================================================

splitter  = CharacterTextSplitter(
    separator=' ',
    chunk_size = 12,
    chunk_overlap = 0
)

# ==============================================================================
# Split text
# ==============================================================================

chunks = splitter.split_text(text)

print('\nTotal chunks:', len(chunks))
for index, chunk in enumerate(chunks, start=1):
    print(f'Chunk {index}: {repr(chunk)}')
    print('Length is :' ,len(chunk))