'''
Program 4 — Proving That Recursive Splitting Goes Deeper
'''

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


# ========================================
# ORIGINAL TEXT
# ========================================

text = "AAA|ABCDEFGHIJ|BBB"


# ========================================
# CREATE SPLITTER
# ========================================

splitter = RecursiveCharacterTextSplitter(
    separators=["|", ""],
    chunk_size=5,
    chunk_overlap=0,
    keep_separator=False
)


# ========================================
# SPLIT TEXT
# ========================================

chunks = splitter.split_text(text)


# ========================================
# DISPLAY RESULTS
# ========================================

for index, chunk in enumerate(chunks, start=1):

    print(f"Chunk {index}: {repr(chunk)}")