'''
Program 7 — Complete Persistent Course Search Application
Goal: Build a small menu-driven application that can store, search, filter, update and delete course information.
Friends, this is our Day-5 master program.
Save as day5_chroma_course_manager.py.
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

load_dotenv()

# =========================================
# STEP 1 — EMBEDDING MODEL
# =========================================

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

# =========================================
# STEP 2 — PERSISTENT CHROMA
# =========================================

vector_store = Chroma(
    collection_name="durgasoft_courses",
    embedding_function=embeddings,
    persist_directory="./durgasoft_chroma_db"
)

# =========================================
# STEP 3 — INITIAL DATA
# =========================================

initial_courses = [
    (
        "python_101",
        "Python is used for programming, automation and AI.",
        "Python",
        "Beginner"
    ),
    (
        "java_102",
        "Java is used for enterprise application development.",
        "Java",
        "Beginner"
    ),
    (
        "langchain_103",
        "LangChain is used to build LLM applications.",
        "LangChain",
        "Advanced"
    ),
    (
        "sql_104",
        "SQL is used to work with relational databases.",
        "SQL",
        "Beginner"
    )
]

# Insert only missing records
existing_ids = set(vector_store.get()["ids"])

for course_id, content, course, level in initial_courses:

    if course_id not in existing_ids:

        vector_store.add_documents(
            documents=[
                Document(
                    page_content=content,
                    metadata={
                        "course": course,
                        "level": level
                    }
                )
            ],
            ids=[course_id]
        )

# =========================================
# STEP 4 — DISPLAY ALL RECORDS
# =========================================

def show_documents():

    records = vector_store.get()

    print("\nSTORED DOCUMENTS")
    print("----------------")

    for doc_id, text in zip(
        records["ids"],
        records["documents"]
    ):
        print(doc_id, ":", text)

# =========================================
# STEP 5 — SIMILARITY SEARCH
# =========================================

def search_documents():

    query = input("Enter your question: ").strip()

    if not query:
        print("Please enter a question.")
        return

    results = vector_store.similarity_search(
        query=query,
        k=3
    )

    print("\nSEARCH RESULTS")

    for index, doc in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Content:", doc.page_content)
        print("Metadata:", doc.metadata)

# =========================================
# STEP 6 — FILTER BY LEVEL
# =========================================

def filter_documents():

    level = input(
        "Enter level (Beginner/Advanced): "
    ).strip()

    if level not in ["Beginner", "Advanced"]:
        print("Invalid level.")
        return

    query = input("Enter search question: ").strip()

    if not query:
        print("Please enter a question.")
        return

    results = vector_store.similarity_search(
        query=query,
        k=3,
        filter={"level": level}
    )

    print("\nFILTERED RESULTS")

    for doc in results:
        print(doc.page_content)
        print(doc.metadata)

# =========================================
# STEP 7 — UPDATE DOCUMENT
# =========================================

def update_course():

    doc_id = input("Enter document ID: ").strip()

    record = vector_store.get(ids=[doc_id])

    if not record["ids"]:
        print("Document not found.")
        return

    new_content = input(
        "Enter updated course information: "
    ).strip()

    if not new_content:
        print("Content cannot be empty.")
        return

    existing_metadata = record["metadatas"][0] or {}

    updated_document = Document(
        page_content=new_content,
        metadata=existing_metadata
    )

    vector_store.update_document(
        document_id=doc_id,
        document=updated_document
    )

    print("Document updated successfully.")

# =========================================
# STEP 8 — DELETE DOCUMENT
# =========================================

def delete_course():

    doc_id = input("Enter document ID: ").strip()

    record = vector_store.get(ids=[doc_id])

    if not record["ids"]:
        print("Document not found.")
        return

    vector_store.delete(ids=[doc_id])

    print("Document deleted successfully.")

# =========================================
# STEP 9 — MENU
# =========================================

while True:

    print("\n===== CHROMA COURSE MANAGER =====")
    print("1. Show All Documents")
    print("2. Similarity Search")
    print("3. Filter by Level")
    print("4. Update Document")
    print("5. Delete Document")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        show_documents()

    elif choice == "2":
        search_documents()

    elif choice == "3":
        filter_documents()

    elif choice == "4":
        update_course()

    elif choice == "5":
        delete_course()

    elif choice == "6":
        print("Thank you. Application closed.")
        break

    else:
        print("Invalid choice. Please try again.")