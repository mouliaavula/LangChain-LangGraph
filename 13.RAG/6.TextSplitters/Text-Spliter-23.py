'''
Program 1 — One Large Chunk vs Multiple Chunks
-----------------------------------------------
Goal: Observe how changing chunk size changes the number of chunks.
We will use a string containing 20 characters.

'''

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


# ========================================
# ORIGINAL TEXT
# ========================================

text = "ABCDEFGHIJKLMNOPQRST"


# ========================================
# DIFFERENT CHUNK SIZES
# ========================================

chunk_sizes = [20, 10, 5]


# ========================================
# RUN EXPERIMENTS
# ========================================

for size in chunk_sizes:

    splitter = RecursiveCharacterTextSplitter(
        separators=[""],
        chunk_size=size,
        chunk_overlap=0
    )

    chunks = splitter.split_text(text)

    print("\nCHUNK SIZE:", size)
    print("TOTAL CHUNKS:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):

        print(
            f"Chunk {index}: {chunk}"
        )
