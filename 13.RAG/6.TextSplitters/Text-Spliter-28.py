from langchain_text_splitters import RecursiveCharacterTextSplitter

# STEP 1: Educational notes - Connected paragraphs
#Paragraph1- variables, paragraph-2: data types, paragraph-3: conversions

text = """
Python variables store values. For example, age = 20 stores the value 20 in a variable named age. We can later use age in calculations and print statements. The value in a variable can change while a program runs.

Every value has a data type. The value 20 is an integer, 20.5 is a float, and "20" is a string. Even though 20 and "20" look similar, Python treats them differently. We must understand data types before performing operations.

Sometimes a program receives age as the string "20" from a form. To add 5 to this age, we first convert it into an integer using int("20"). This process is called type conversion. Type conversion connects variables and data types in practical programs.
"""

print("Total Text Length:", len(text))

# STEP 2: Compare different settings

for size, overlap in [(100, 0), (250, 0), (250, 50), (1000, 0)]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=overlap,
        separators=[" ", ""]
    )

    chunks = splitter.split_text(text)

    print(f"\nChunk Size: {size}, Overlap: {overlap}")
    print("Total Chunks:", len(chunks))

    for i, chunk in enumerate(chunks, 1):
        print(f"\nChunk {i}:")
        print(chunk)
        print("-" * 40)