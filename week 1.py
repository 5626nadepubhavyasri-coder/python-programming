import numpy as np

A=np.array([[1,4,3],[2,3,1],[1,2,3]])

if A.shape[0]==A.shape[1]:
    print("The Given matrix is square")
    ev=np.linalg.eigvals(A)
    print("The eigen values of A are ",ev)
    print("The order of the matrix is :",A.shape)

else:
    print("Sorry not a square matrix")
    print("The order of the matrix is :",A.shape)
