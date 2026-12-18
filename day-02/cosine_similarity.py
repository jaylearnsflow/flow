import numpy as np
import time


def cosine_similarity_loop(a, b):
    if len(a) != len(b):
        raise ValueError("Vectors must have equal dimensions")

    dot_product = 0.0
    magnitude_a = 0.0
    magnitude_b = 0.0

    for i in range(len(a)):
        dot_product += a[i] * b[i]
        magnitude_a += a[i] ** 2
        magnitude_b += b[i] ** 2

    denominator = np.sqrt(magnitude_a) * np.sqrt(magnitude_b)

    if denominator == 0:
        raise ValueError("Zero vector detected")

    return dot_product / denominator


def cosine_similarity_numpy(a, b):
    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        raise ValueError("Zero vector detected")

    return float(np.dot(a, b) / denominator)


def main():
    np.random.seed(42)

    a = np.random.rand(1_000_000)
    b = np.random.rand(1_000_000)

    start = time.perf_counter()
    loop_result = cosine_similarity_loop(a, b)
    loop_time = time.perf_counter() - start

    start = time.perf_counter()
    numpy_result = cosine_similarity_numpy(a, b)
    numpy_time = time.perf_counter() - start

    print("Loop result:", loop_result)
    print("NumPy result:", numpy_result)

    print("Results match:",
          np.isclose(loop_result, numpy_result))

    print("Loop time:", loop_time)
    print("NumPy time:", numpy_time)

    print("Speedup:", loop_time / numpy_time)


if __name__ == "__main__":
    main()
