'''
Compare meaning by cosine similarity
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
import math

def cosine_similarity(v1,v2):
    if len(v1) != len(v2):
        raise ValueError('Dimensions must match')
    dot = sum(x * y for x,y in zip(v1,v2))
    mag_v1 = math.sqrt(sum(x * x for x in v1))
    mag_v2 = math.sqrt(sum(x * x for x in v2))
    if mag_v1 == 0 or mag_v2 == 0:
        raise ValueError('Zero vector is not supported')
    return dot/(mag_v1 * mag_v2)

s1 = 'I want to learn python.'
s2 = 'How can i study python programming?'
s3 = 'Weather is too hot today'

embed = OpenAIEmbeddings(model='text-embedding-3-small')
v1,v2,v3 = [embed.embed_query(q) for q in (s1,s2,s3)]
print('Related:',round(cosine_similarity(v1,v2),4))
print('Unrelated:',round(cosine_similarity(v1,v3),4))

'''
Expected observation: the related Python sentences will generally have a higher cosine-similarity score than the unrelated
weather sentence. Exact scores depend on model output.
'''
