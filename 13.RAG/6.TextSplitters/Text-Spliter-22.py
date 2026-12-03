'''
Program 8 — Practical Company Policy Document

'''

from langchain_core.documents import Document

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


# ========================================
# CREATE SAMPLE COMPANY POLICY DOCUMENT
# ========================================

document = Document(
    page_content=(
        "ATTENDANCE POLICY\n"
        "Employees must report by 9 AM.\n\n"
        "LEAVE POLICY\n"
        "Employees receive 12 casual leaves.\n\n"
        "WORK FROM HOME\n"
        "Manager approval is required."
    ),
    metadata={
        "source": "company_policy.txt"
    }
)


# ========================================
# CREATE RECURSIVE SPLITTER
# ========================================

splitter = RecursiveCharacterTextSplitter(
    chunk_size=60,
    chunk_overlap=0,
    separators=["\n\n", "\n", " ", ""]
)


# ========================================
# SPLIT DOCUMENT
# ========================================

chunks = splitter.split_documents([document])


# ========================================
# DISPLAY RESULTS
# ========================================

print("TOTAL CHUNKS:", len(chunks))


for index, chunk in enumerate(chunks, start=1):

    print(f"\nCHUNK {index}")
    print("-" * 30)

    print(chunk.page_content)

    print("LENGTH:", len(chunk.page_content))

    print("SOURCE:", chunk.metadata["source"])
