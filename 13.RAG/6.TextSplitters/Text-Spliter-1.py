'''
Fixed-Size Chunking Using Python:First Simple Python Program — Splitting Text Without Overlap

'''
#========================================================================================
# original text
#========================================================================================
text = 'ABCDEFGHIJKL'

#========================================================================================
# Configure chunk size
#========================================================================================
chunk_size = 5

#========================================================================================
# Create chunks
#========================================================================================

chunks = []

for i in range(0,len(text),chunk_size):
    chunk = text[i:i+chunk_size]    
    chunks.append(chunk)


#========================================================================================
# Display Results
#========================================================================================    

print("\n Original text is : ",text)
print("\n Length of original text is :",len(text))
print("\n Total chunks :", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f" Chunk {index}: {chunk} and Length is {len(chunk)}")


'''
Note:
for i in range(0, len(text), chunk_size):
Here:
range(0, 12, 5)
generates:
0
5
10

'''