'''
Build Your Own AI PDF Quiz Generator Using LangChain
'''
from pathlib import Path 
#from dotenv import load_dotenv 
from langchain_community.document_loaders import PyPDFLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_openai import ChatOpenAI 
from langchain_core.prompts import ChatPromptTemplate 
from langchain_core.output_parsers import StrOutputParser 

#load_dotenv() 

PDF_FILE = "sample.pdf"   # Any text-based PDF 
OUTPUT_FILE = "questions.txt" 


QUESTIONS_PER_CHUNK = 3 
# Step 1: Load PDF 
pages = PyPDFLoader(PDF_FILE).load() 

# Step 2: Split pages 
splitter = RecursiveCharacterTextSplitter( 
    chunk_size=1500, 
    chunk_overlap=150 
) 
chunks = [c for c in 
splitter.split_documents(pages) 
if c.page_content.strip()] 
if not chunks: 
    raise ValueError("PDF contains no readable text") 

# Step 3: Build LCEL chain 
prompt = ChatPromptTemplate.from_template(""" 
Generate up to {count} useful MCQs from the text. 
Use only the supplied text. 
For each question, include: - Question - A, B, C, D options - Correct Answer - Short technical explanation 
If there is not enough information, generate 
fewer. 
Do not add an introduction or closing paragraph. 

Text: 
{text} 
""") 

llm = ChatOpenAI(model="gpt-4o-mini", 
temperature=0) 
chain = prompt | llm | StrOutputParser() 

# Step 4: Print and write directly to TXT 
with open(OUTPUT_FILE, "w", encoding="utf-8") as file: 
    header = (f"AI PDF QUESTION BANK\n" 
              f"Source: {PDF_FILE}\n" 
              f"Pages: {len(pages)}\n" 
              f"Chunks: {len(chunks)}\n") 
    print(header) 
    file.write(header + "\n") 
  
    for index, chunk in enumerate(chunks, start=1): 
        page_index = chunk.metadata.get("page") 
        page_no = (page_index + 1 
                   if isinstance(page_index, int) 
                   else "Unknown") 
        title = f"\n--- CHUNK {index} | PAGE {page_no} ---\n" 
        print(title) 
        file.write(title) 
  
        try: 
            questions = chain.invoke({ 
                "text": chunk.page_content, 
                "count": QUESTIONS_PER_CHUNK 
            }) 
        except Exception as error: 
            message = f"Failed to process chunk: {error}\n" 
print(message) 
file.write(message) 
continue 
print(questions) 
file.write(questions + "\n") 
file.flush() 
print(f"\nCompleted. Questions saved to 
{OUTPUT_FILE}")