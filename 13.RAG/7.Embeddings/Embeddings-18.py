'''
Program - 1 Calculate cosine similarity between two vectors
'''

import math

vector1 = [1,0]
vector2 = [0.8,0.6]

dot_product = sum(
    x * y for x,y in zip(vector1, vector2)
)

v1_magnitude = math.sqrt(sum(x * x for x in vector1))
v2_magnitude = math.sqrt(sum(x * x for x in vector2))

similarity_score = dot_product / (v1_magnitude * v2_magnitude)

print('Vector 1:',vector1)
print('Vector 2:', vector2)
print('Dot product is:',dot_product)
print('V1 magnitude :', v1_magnitude)
print('V2 magnitude:',v2_magnitude)
print('Cosine similarity:', round(similarity_score,4))

'''
Expected result: Dot product: 0.8; magnitudes: 1.0 and 1.0; cosine similarity: 0.8.
'''