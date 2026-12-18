import numpy as np

A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

B = np.array([
    [1, 2],
    [3, 4],
    [5, 6]
])

# Matrix multiplication
result = A @ B

print("A shape:", A.shape)
print("B shape:", B.shape)
print("Result:")
print(result)
print("Result shape:", result.shape)