
import numpy as np
import time

scores = np.random.rand(100_000)

# Version 1: Python loops
def softmax_loop(x):
    x = x - max(x)
    exp_values = [np.exp(value) for value in x]
    total = sum(exp_values)
    return [value / total for value in exp_values]

# Version 2: NumPy vectorization
def softmax_numpy(x):
    x = x - np.max(x)
    exp_values = np.exp(x)
    return exp_values / np.sum(exp_values)

# Benchmark loop version
start = time.perf_counter()
result_loop = softmax_loop(scores)
loop_time = time.perf_counter() - start

# Benchmark NumPy version
start = time.perf_counter()
result_numpy = softmax_numpy(scores)
numpy_time = time.perf_counter() - start

print("Loop time:", loop_time)
print("NumPy time:", numpy_time)
print("Results match:", np.allclose(result_loop, result_numpy))
print("Probability sum:", np.sum(result_numpy))
print("Speedup:", loop_time / numpy_time)
