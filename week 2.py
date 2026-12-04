import numpy as np

# Define the matrix
A = np.array([[4, 2],
              [1, 3]])

# Find Eigenvalues and Eigenvectors
eigenvalues, eigenvectors = np.linalg.eig(A)

print("Matrix A:")
print(A)

print("\nEigenvalues are:")
print(eigenvalues)

print("\nEigenvectors are:")
print(eigenvectors)
