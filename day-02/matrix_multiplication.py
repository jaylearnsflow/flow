
import numpy as np
import time


def matrix_multiply_loop(A, B):
    rows_a, cols_a = A.shape
    rows_b, cols_b = B.shape

    if cols_a != rows_b:
        raise ValueError("Incompatible matrix dimensions")

    result = np.zeros((rows_a, cols_b))

    for i in range(rows_a):
        for j in range(cols_b):
            for k in range(cols_a):
                result[i, j] += A[i, k] * B[k, j]

    return result


def matrix_multiply_numpy(A, B):
    return A @ B


def benchmark(function, A, B):
    start = time.perf_counter()
    result = function(A, B)
    elapsed = time.perf_counter() - start
    return result, elapsed


def main():
    np.random.seed(42)

    A = np.random.rand(100, 100)
    B = np.random.rand(100, 100)

    loop_result, loop_time = benchmark(
        matrix_multiply_loop, A, B
    )

    numpy_result, numpy_time = benchmark(
        matrix_multiply_numpy, A, B
    )

    print("Loop time:", loop_time)
    print("NumPy time:", numpy_time)

    print("Results match:",
          np.allclose(loop_result, numpy_result))

    print("Speedup:", loop_time / numpy_time)


if __name__ == "__main__":
    main()
