'''Program 5 — Keyword Search vs Semantic Search
Requirement: Compare exact-word matching with meaning-based search using real embeddings.
API key required: Yes.
'''
import re
import math
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
load_dotenv()
# DOCUMENTS
documents = [
    "LangChain helps developers create AI agents and chatbots.",
    "Java is widely used for enterprise applications.",
    "Python supports automation and scripting."
]
# USER QUERY
query = "How can I build intelligent assistants?"
# KEYWORD SEARCH
stop_words = {"how", "can", "i"}
query_words = set(
    re.findall(r"\b\w+\b", query.lower())
) - stop_words
print("KEYWORD SEARCH RESULTS")
print("----------------------")
keyword_matches = []
for document in documents:
    document_words = set(
        re.findall(r"\b\w+\b", document.lower())
    )
    if query_words & document_words:
        keyword_matches.append(document)
print(keyword_matches)
# SEMANTIC SEARCH
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)
document_vectors = embeddings.embed_documents(
    documents
)
query_vector = embeddings.embed_query(query)
# COSINE SIMILARITY
def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        raise ValueError("Zero vector not supported")
    return dot / (norm_a * norm_b)
# RANK DOCUMENTS
results = []
for document, vector in zip(
    documents,
    document_vectors
):
    score = cosine_similarity(
        query_vector,
        vector
    )
    results.append((document, score))
results.sort(
    key=lambda item: item[1],
    reverse=True
)
# DISPLAY RESULTS
print("\nSEMANTIC SEARCH RESULTS")
print("-----------------------")
for document, score in results:
    print(
        f"{score:.4f} | {document}"
    )
'''
Expected output: Keyword search returns []. Semantic search may rank the LangChain document
highly. Actual scores and ranking depend on the model.
Learning conclusion: Keyword search matches words; semantic search can match related meanings.
Both are useful
'''