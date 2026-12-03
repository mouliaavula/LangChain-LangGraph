'''
Program -2  Reusable cosine similarity function 
'''
import math
 
def cosine_similarity(v1,v2):
    if len(v1) != len(v2):
         raise ValueError('Vector dimensions must match')
    if not  v1:
         raise ValueError('Vector 1 can not be empty')
     
    if not v2:
         raise ValueError('Vector 2 can not be empty')
     
    dot_product = sum(x*y for x,y in zip(v1,v2))
     
    v1_magnitude = math.sqrt(sum(x * x for x in v1))
    v2_magnitude = math.sqrt(sum(x * x for x in v2))
     
    if v1_magnitude == 0 or v2_magnitude == 0:
        raise ValueError('Cosine similarity undefined for zero vectors')    

    return dot_product/(v1_magnitude * v2_magnitude)

v1 = [1, 0]
v2 = [0.8, 0.6]
v3 = [0, 1]
v4 = [-1, 0]
print(
    "Vector 1 vs Vector 2:",
    round(cosine_similarity(v1, v2), 2)
)
print(
    "Vector 1 vs Vector 3:",
    round(cosine_similarity(v1, v3), 2)
)
print(
    "Vector 1 vs Vector 4:",
    round(cosine_similarity(v1, v4), 2)
)

'''
Expected result: 0.8, 0.0, -1.0.
'''