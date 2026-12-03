from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

sentences  = [
    'I want to learn python',
    'I want to study python programming',
    'The weather is very hot.'           
]

embed = OpenAIEmbeddings(model='text-embedding-3-small') 
for sentence in sentences:
    vector = embed.embed_query(sentence)
    print(sentence, len(vector),vector[:3])
    
    '''
    Expected: all three vectors have 1,536 components under the default model configuration, even though their words and
meanings differ.
    '''
    