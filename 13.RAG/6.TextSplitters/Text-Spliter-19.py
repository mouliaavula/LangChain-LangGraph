'''
Program 5 — Understanding Chunk Overlap
'''

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


text = "ABCDEFGHIJKL"


splitter = RecursiveCharacterTextSplitter(
    separators=[""],
    chunk_size=5,
    chunk_overlap=2
)


chunks = splitter.split_text(text)


print("CHUNK SIZE:", 5)
print("CHUNK OVERLAP:", 2)
print("TOTAL CHUNKS:", len(chunks))


for index, chunk in enumerate(chunks, start=1):

    print(f"Chunk {index}: {chunk}")
