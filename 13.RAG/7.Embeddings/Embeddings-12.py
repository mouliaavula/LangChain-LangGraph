'''
Embed multiple texts
'''

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()
embed = OpenAIEmbeddings(model='text-embedding-3-small')


texts = [
    'Python is a programming language.',
    'Java is a enterprise language.',
    'Langchain helps to build LLM Applications'
]

vectors= embed.embed_documents(texts)
print('Total texts:',len(texts))
print('Total vectors:',len(vectors))
for index,vector in enumerate(vectors,start=1):
    print(index,'dimension:',len(vector),'first five:',vector[:5])
    
'''
Expected: 3 input texts → 3 vectors; each vector has 1536 dimensions under the selected default model.
'''
    