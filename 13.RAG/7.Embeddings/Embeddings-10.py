'''
Inspect vector values and types
'''
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

embed = OpenAIEmbeddings(model='text-embedding-3-small')
vector =  embed.embed_query('AI is changing software')

print('Type is:',type(vector))
print('Dimension:',len(vector))
print('Type of element:',type(vector[0]))

for i, value in enumerate(vector[:5],start=1):
    print(i, value)

