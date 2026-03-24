import numpy as np


print("Enter elements of 5x3 matrix:")
matrix1 = []
for i in range(5):
    row = list(map(int, input(f"Enter 3 values for row {i+1}: ").split()))
    matrix1.append(row)


print("\nEnter elements of 3x2 matrix:")
matrix2 = []
for i in range(3):
    row = list(map(int, input(f"Enter 2 values for row {i+1}: ").split()))
    matrix2.append(row)


A = np.array(matrix1)
B = np.array(matrix2)


product = np.dot(A, B)


print("\nMatrix A (5x3):")
print(A)

print("\nMatrix B (3x2):")
print(B)

print("\nProduct Matrix (5x2):")
print(product)