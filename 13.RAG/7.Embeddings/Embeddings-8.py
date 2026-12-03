'''
Short text vs long text
'''
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

sentences =[
    'Python',
    'Python is easy to learn',
    'Python is widely used in python automation'
]

embed = OpenAIEmbeddings(model='text-embedding-3-small')

for sentence in sentences:
    vector = embed.embed_query(sentence)
    print('Characters:',len(sentence), 'Dimension:',len(vector))

'''
Key idea: input character count is not the embedding dimension. Output dimensions depend on the model and its
configuration (within allowed input limits).
'''
