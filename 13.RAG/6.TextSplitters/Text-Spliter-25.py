'''
Program 5 — Real-Life Experiment Using Company Policies
---------------------------------------------------------
Friends, until now we used alphabet examples.
That was useful for understanding exact chunk sizes and overlap.
Now let us use meaningful text.
Suppose our document contains three company policies.
'''

from langchain_core.documents import Document

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


# ========================================
# CREATE COMPANY POLICY DOCUMENT
# ========================================

document = Document(
    page_content=(
        "ATTENDANCE POLICY\n"
        "Employees must report to the office by 9 AM.\n\n"

        "LEAVE POLICY\n"
        "Employees receive 12 casual leaves every year.\n\n"

        "WORK FROM HOME POLICY\n"
        "Employees need manager approval to work from home."
    ),
    metadata={
        "source": "company_policy.txt",
        "department": "HR"
    }
)


# ========================================
# DIFFERENT CHUNK SIZES
# ========================================

chunk_sizes = [40, 80, 200]


# ========================================
# RUN EXPERIMENTS
# ========================================

for size in chunk_sizes:

    print("\n" + "=" * 45)
    print("CHUNK SIZE:", size)
    print("=" * 45)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=0
    )

    chunks = splitter.split_documents(
        [document]
    )

    print("TOTAL CHUNKS:", len(chunks))

    for index, chunk in enumerate(
        chunks,
        start=1
    ):

        print(f"\nCHUNK {index}")
        print("-" * 30)

        print(chunk.page_content)

        print(
            "LENGTH:",
            len(chunk.page_content)
        )

        print(
            "SOURCE:",
            chunk.metadata["source"]
        )
        
        
'''
What Students Should Observe
Run the program and compare the output for all three configurations.
Chunk size	What to examine
40	Are policy headings separated from their explanations?
80	Are related headings and policy details kept together?
200	Do multiple different policies appear in one chunk?
'''
        