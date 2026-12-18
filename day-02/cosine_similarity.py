
import numpy as np

def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    dot_product = np.dot(a, b)

    magnitude_a = np.linalg.norm(a)
    magnitude_b = np.linalg.norm(b)

    denominator = magnitude_a * magnitude_b

    if denominator == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors")

    return float(dot_product / denominator)


a = np.array([1, 2, 3])
b = np.array([2, 4, 6])

print(a)
print(b)
print(cosine_similarity(a, b))

a = np.array([1, 2, 3])
b = np.array([3, 2, 1])

print(a)
print(b)
print(cosine_similarity(a, b))
