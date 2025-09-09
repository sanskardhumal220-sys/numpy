import numpy as np

A = np.array([[1,2],[3,4]])
B = np.array([[5,6],[7,8]])
# A aur B dono 2×2 matrices hain
print("Dot Product:\n", np.dot(A,B))  #Dot product matrix multiplication hota hai Ye row × column multiplication hai
print("Transpose of A:\n", A.T)  #Rows aur columns ko swap kar deta hai First row → first column, second row → second column
print("Inverse of A:\n", np.linalg.inv(A)) #Inverse matrix A ka “ulta” hota hai
