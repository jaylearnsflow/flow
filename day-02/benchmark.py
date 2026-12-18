
import numpy as np
import time

SIZE = 100_000

a = np.random.rand(SIZE)
b = np.random.rand(SIZE)

# 1. Element-wise multiplication using Python loops
start = time.perf_counter()

loop_result = [a[i] * b[i] for i in range(SIZE)]

loop_time = time.perf_counter() - start

# 2. NumPy vectorized multiplication
start = time.perf_counter()

numpy_result = a * b

numpy_time = time.perf_counter() - start

print("Loop time:", loop_time)
print("NumPy time:", numpy_time)
print("Results match:", np.allclose(loop_result, numpy_result))
print("Speedup:", loop_time / numpy_time)
