'''Program 6 — Metadata Filtering with Manual Vector
Search
Requirement: Search only documents belonging to the AI category and return the top two matching
results.
API key required: No.
'''
import math
# SAMPLE DOCUMENT RECORDS
records = [
    {
        "id": "D1",
        "text": "AI Agents",
        "metadata": {"category": "AI"},
        "embedding": [1.0, 0.0]
    },
    {
        "id": "D2",
        "text": "Java Programming",
        "metadata": {"category": "Programming"},
        "embedding": [0.0, 1.0]
    },
    {
        "id": "D3",
        "text": "Machine Learning",
        "metadata": {"category": "AI"},
        "embedding": [0.8, 0.2]
    },
    {
        "id": "D4",
        "text": "Python Programming",
        "metadata": {"category": "Programming"},
        "embedding": [0.6, 0.4]
    }
]
        
        
        
# USER SEARCH REQUIREMENTS
query_vector = [1.0, 0.0]
required_category = "AI"
k = 2
# SIMILARITY FUNCTION
def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    magnitude_a = math.sqrt(
        sum(x * x for x in a)
    )
    magnitude_b = math.sqrt(
        sum(y * y for y in b)
    )
    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError("Zero vector not supported")
    return dot / (
        magnitude_a * magnitude_b
    )
# FILTER USING METADATA
filtered_records = [
    record
    for record in records
    if record["metadata"]["category"]
    == required_category
]
# CALCULATE SIMILARITY
results = []
for record in filtered_records:
    score = cosine_similarity(
        query_vector,
        record["embedding"]
    )
    results.append((record, score))
# SORT AND TAKE TOP K
results.sort(
    key=lambda item: item[1],
    reverse=True
)
top_results = results[:k]
# DISPLAY RESULTS
print("Filtered Category:", required_category)
for record, score in top_results:
    print(
        record["id"],
        record["text"],
        round(score, 4)
    )
'''    
Expected output
Filtered Category: AI
D1 AI Agents 1.0
D3 Machine Learning 0.9701
Learning conclusion: Filter by metadata, calculate similarity, sort and select the top k results
'''