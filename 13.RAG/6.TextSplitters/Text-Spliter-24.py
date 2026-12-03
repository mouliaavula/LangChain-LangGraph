'''
Program 2 — Comparing Different Overlaps
'''
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


# ========================================
# ORIGINAL TEXT
# ========================================

text = "ABCDEFGHIJKLMNOPQRST"


# ========================================
# FIXED CHUNK SIZE
# ========================================

chunk_size = 6


# ========================================
# DIFFERENT OVERLAPS
# ========================================

overlap_values = [0, 2, 4]


# ========================================
# RUN EXPERIMENTS
# ========================================

for overlap in overlap_values:

    splitter = RecursiveCharacterTextSplitter(
        separators=[""],
        chunk_size=chunk_size,
        chunk_overlap=overlap
    )

    chunks = splitter.split_text(text)

    print("\nCHUNK OVERLAP:", overlap)
    print("TOTAL CHUNKS:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):

        print(
            f"Chunk {index}: {chunk}"
        )