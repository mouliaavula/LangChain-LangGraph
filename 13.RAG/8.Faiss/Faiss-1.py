import faiss

import numpy as np

#1 Create Sample Vectors

vectors = np.array([
        [1.0, 0.0],
        [0.0,1.0],
        [0.8,0.2]
    ],
     dtype='float32'              )

print('Vector shape is:',vectors.shape)

#2 Check dimensions
 
dimensions = vectors.shape[1]

#3 Create Faiss index 
index = faiss.IndexFlatL2(dimensions)
#4 Add vectors 
index.add(vectors)

#5 Create query vector
query = np.array([[1.0,0.0]],dtype='float32')

#6 Search
distances,indices = index.search(query,k=2)
#7 Display results
print('Vector dimensions:',index.d)
print('Total stored vectors:',index.ntotal)
print('\nQuery Vector:',query[0])

for i in range(len(indices[0])):
    position = indices[0][1]
    vector = vectors[position]
    distance = distances[0][1]
    print('\nRank:',i+1)
    print('Vector position:',position)
    print('nearest vector :',vector)
    print('Squared L2 distance:round(float(distance),4)')
    
 



 

