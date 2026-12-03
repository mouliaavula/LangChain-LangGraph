'''
Program 6 — Understanding keep_separator
'''
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


text = "AAA|BBB|CCC"


splitter = RecursiveCharacterTextSplitter(
    separators=["|", ""],
    chunk_size=4,
    chunk_overlap=0,
    keep_separator="start"
)


chunks = splitter.split_text(text)


for index, chunk in enumerate(chunks, start=1):

    print(f"Chunk {index}: {repr(chunk)}")
