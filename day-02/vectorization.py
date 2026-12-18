
import numpy as np
import time

SIZE = 1_000_000

# Python list
numbers = list(range(SIZE))

start = time.perf_counter()

python_result = [x * 2 for x in numbers]

python_time = time.perf_counter() - start


# NumPy array
array = np.arange(SIZE)

start = time.perf_counter()

numpy_result = array * 2

numpy_time = time.perf_counter() - start


print(f"Python time: {python_time:.6f} seconds")
print(f"NumPy time:  {numpy_time:.6f} seconds")

print("Results match:", np.array_equal(
    python_result, numpy_result
))

print(f"Speedup: {python_time / numpy_time:.2f}x")
