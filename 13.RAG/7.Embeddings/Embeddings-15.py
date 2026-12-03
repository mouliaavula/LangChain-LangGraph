'''
Program 4 Text splitting plus embeddings
split one document , embed every chunk and display source metadata 
'''
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

embed = OpenAIEmbeddings(model='text-embedding-3-small')

documents = Document(
    page_content =('Python supports AI automation.'
                   'Langchain helps to create LLM applications.'
                   'LangGraph is supports for stateful workflows.'*3),
    metadata = {
        'source':'ai_course.txt'
    }
)

splitter = RecursiveCharacterTextSplitter(
    chunk_size= 100,
    chunk_overlap=20
)

chunks = splitter.split_documents([documents])

texts = [chunk.page_content for chunk in chunks]
vectors = embed.embed_documents(texts)
print('chunks:', len(chunks))
print('vectors:', len(vectors))
for i, (chunk, vector) in enumerate(zip(chunks,vectors),1):
    print(i, chunk.page_content, chunk.metadata,len(vector))
    print('==============================================')
    
'''
Expected: Four valid vectors; then “All embeddings validated successfully.”

'''