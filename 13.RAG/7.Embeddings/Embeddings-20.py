'''
Program - 3 Dot product vs cosine similarity vs Euclidean Distance
'''

import math

def dot_product(v1,v2):
    if len(v1) != len(v2):
        raise ValueError('Vector dimensions must match')
    return sum(x * y for x,y in zip(v1,v2))

def magnitude(v):
    return math.sqrt(sum(x * x for x in v))

def cosine_similarity(v1,v2):
    denominator = magnitude(v1) * magnitude(v2)
    if denominator == 0:
        raise ValueError('Zero vector can not be supported')
    return dot_product(v1,v2)/denominator

def euclidean_distance(v1,v2):
    if len(v1) != len(v2):
        raise ValueError("Dimensions must match")    
    return math.sqrt(sum((x-y)**2 for x,y in zip(v1,v2)))

v1 = [1, 0]
v2 = [2, 0]
print("Dot Product:", dot_product(v1, v2))
print(
    "Cosine Similarity:",
    cosine_similarity(v1, v2)
)
print(
    "Euclidean Distance:",
    euclidean_distance(v1, v2)
)
'''
Expected result: Dot product: 2; cosine similarity: 1.0; Euclidean distance: 1.0.
'''