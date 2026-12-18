import numpy as np

a = np.random.rand(5, 1, 3)
b = np.random.rand(1, 4, 3)

c = a + b

print("A:", a.shape)
print("B:", b.shape)
print("C:", c.shape)