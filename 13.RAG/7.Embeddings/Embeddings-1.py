'''
Program 1 — Understanding a Numerical Vector
Aim: Create a numerical vector; print its type, dimensions, first component and all values.
'''

# ========================================
# PROGRAM 1 — UNDERSTANDING VECTORS
# ========================================

vector = [0.12,-0.35,0.78,0.41]
print('Vector:',vector)
print('\nType:', type(vector))
print('\nDimensions:',len(vector))
print('\nFirst Component:', vector[0])
print('\nAll Components:')
for index ,value in enumerate(vector,start=1):
    print(f'Dimension {index}:{value}')
    


