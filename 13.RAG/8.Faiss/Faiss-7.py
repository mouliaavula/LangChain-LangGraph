'''
Mini project: DURGASOFT course search
Combine Documents, splitting, embeddings, FAISS and user-driven semantic search.
OpenAI API required.
'''
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
load_dotenv()
documents = [
    Document(
        page_content=(
            "Python is a beginner-friendly programming "
            "language. It is used for automation, "
            "data science, machine learning, web "
            "development and scripting."
        ),
        metadata={
            "course": "Python",
            "department": "Programming",
            "source": "python_course.txt"
        }
    ),
    Document(
        page_content=(
            "Java is an object-oriented programming "
            "language. It is commonly used for "
            "enterprise software, backend applications "
            "and large-scale business systems."
        ),
        metadata={
            "course": "Java",
            "department": "Programming",
            "source": "java_course.txt"
        }
    ),
    Document(
        page_content=(
            "LangChain is a framework for developing "
            "applications using large language models. "
            "It supports prompts, document processing, "
            "retrieval, tool integration and AI agents."
        ),
        metadata={
            "course": "LangChain",
            "department": "Artificial Intelligence",
            "source": "langchain_course.txt"
        }
    ),
    Document(
        page_content=(
            "AWS provides cloud computing services "
            "including computing, storage, networking "
            "and application deployment infrastructure."
        ),
        metadata={
            "course": "AWS",
            "department": "Cloud",
            "source": "aws_course.txt"
        }
    )
]
splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=15
)
chunks = splitter.split_documents(
    documents
)
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)
vector_store = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)

print("FAISS VECTOR STORE CREATED")
print("--------------------------")
print("Source Documents:", len(documents))
print("Document Chunks:", len(chunks))
print(
    "Indexed Vectors:",
    vector_store.index.ntotal
)
print(
    "Vector Dimensions:",
    vector_store.index.d
)
query = input(
    "\nEnter your course enquiry: "
).strip()
if not query:
    print("Please enter a valid question.")
else:
    results = vector_store.similarity_search(
        query,
        k=3
    )
    print("\nSEARCH RESULTS")
    print("--------------")
    for index, document in enumerate(
        results,
        start=1
    ):
        print(f"\nRESULT {index}")
        print(
            "Course:",
            document.metadata.get("course")
        )
        print(
            "Department:",
            document.metadata.get("department")
        )
        print(
            "Source:",
            document.metadata.get("source")
        )
        print(
            "Relevant Text:",
            document.page_content
        )
'''
Expected result
Source Documents: 4 | Vector Dimensions: 1536
Document Chunks: actual count | Indexed Vectors: same count
Input: I want to build intelligent AI assistants.
Output: up to 3 matching chunks with course, department, source and text.
Learning conclusion: One document may produce several chunks. Multiple results
may belong to the same course. Chunk count and ranking can vary.
'''