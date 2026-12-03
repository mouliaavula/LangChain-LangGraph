'''
Program-1: Choosing the Right Chunk Size and Chunk Overlap Based on Input Data (FAQ Example)
'''

from langchain_text_splitters import RecursiveCharacterTextSplitter

# STEP 1: Input data - 3 independent Q&A pairs

faqs = [
    """Q1: What is Python?
A1: Python is a high-level programming language. It is widely used in web development, artificial intelligence, data analysis and automation. Its syntax is easy to read, so many beginners start programming with Python. It also offers many ready-made libraries for practical projects.""",

    """Q2: What is Java?
A2: Java is an object-oriented programming language. Developers use it to build enterprise applications, backend services and many large systems. Java programs normally run on the Java Virtual Machine, which helps the same compiled program work on different supported operating systems.""",

    """Q3: What is SQL?
A3: SQL stands for Structured Query Language. We use it to work with relational databases. Common operations include reading rows using SELECT, inserting records using INSERT, modifying data using UPDATE and removing records using DELETE. SQL helps applications manage structured data."""
]

text = "\n\n".join(faqs)

print("Q&A lengths:", [len(faq) for faq in faqs])

# STEP 2: Compare different chunk sizes and overlaps

for size, overlap in [(150, 0), (600, 0), (600, 150), (2000, 0)]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=overlap,
        separators=["\n\n", "\n", " ", ""],
        keep_separator=False
    )

    chunks = splitter.split_text(text)

    print(f"\nChunk Size: {size}, Overlap: {overlap}")
    print("Total Chunks:", len(chunks))

    for i, chunk in enumerate(chunks, 1):
        print(f"\nChunk {i}:")
        print(chunk)
        print("-" * 40)
