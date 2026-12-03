'''
Program 4  Generate real embeddings and Calculate similarity 
'''
import math
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

def cosine_similarity(a,b):
    if len(a) != len(b):
        raise ValueError('Dimensions must match')
    dot_product = sum(x * y for x,y in zip(a,b))
    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(x * x for x in b))
    
    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError('Zero vectors not supported')
    return dot_product / (
        magnitude_a * magnitude_b
    )
    
embed =  OpenAIEmbeddings(model='text-embedding-3-small')

sentence1 = 'I want to learn python'
sentence2 = 'How can I study python programming'
sentence3 = 'The weather is too hot today'

v1 = embed.embed_query(sentence1)
v2 = embed.embed_query(sentence2)
v3 = embed.embed_query(sentence3)

score1 = cosine_similarity(v1,v2)
score2 = cosine_similarity(v1,v3)

print("Sentence 1:", sentence1)
print("\nSentence 2:", sentence2)
print('similarity:',round(score1,4))
print("\nSentence 3:", sentence3)
print('similarity:',round(score2,4))

'''
Expected result: Python-learning sentences should generally score higher than the weather sentence.
'''