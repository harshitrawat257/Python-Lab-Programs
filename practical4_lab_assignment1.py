import numpy as np


identity_matrix = np.identity(4)
print("4x4 Identity Matrix:")
print(identity_matrix)


matrix1 = np.random.randint(1, 10, (3, 3))
matrix2 = np.random.randint(1, 10, (3, 3))

print("\nMatrix A:")
print(matrix1)

print("\nMatrix B:")
print(matrix2)


addition = matrix1 + matrix2
print("\nMatrix Addition (A + B):")
print(addition)


multiplication = np.dot(matrix1, matrix2)
print("\nMatrix Multiplication (A × B):")
print(multiplication)