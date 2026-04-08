import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7])
arr += 1
print(arr)


arr1 = np.array([1, 2, 3, 4, 5, 6, 7])
arr2 = np.array([7, 6, 5, 4, 3, 2, 1])
print(arr1 + arr2)
print(arr1 * arr2)  
print(arr1 // arr2)


# Create two 2x2 matrices
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Method 1: Using the + operator
result_op = A + B

# Method 2: Using np.add()
result_func = np.add(A, B)

print(result_op)
print(result_func)