'''
Program 2 — Understanding the Default Separator
-----------------------------------------------
LangChain uses the default separator:
"\n\n"

Note : if default separator is not available in text then there is no splitting ie
ie complete string is consider as single string

'''

from langchain_text_splitters import CharacterTextSplitter

#==============================================================================
# Original text 
#==============================================================================

text = (
    "Python is easy."
    "Java is powerful."
    "Langchain builds AI App."
)

#==============================================================================
# Create splitter
#==============================================================================

splitter = CharacterTextSplitter(
    chunk_size = 20,
    chunk_overlap = 0
)

# ==========================================================================
# Split text
# ==========================================================================

chunks  = splitter.split_text(text)

#===========================================================================
# Display results
#===========================================================================

print("\nTotal chunks:",len(chunks))
for index,chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}")
    #print(repr(chunk))
    print(chunk)
    print("Length:", len(chunk))
    
    
'''
- str() → Returns a user-friendly representation.
- repr() → Returns a developer-friendly representation, often showing additional details such as quotes.

Ex1: 
name = "Python"

print(str(name))
print(repr(name))

Output:
Python
'Python'

Ex:2
name = "Hello\nWorld"

print(str(name))
print(repr(name))


Output:
Hello
World

'Hello\nWorld'



'''
    