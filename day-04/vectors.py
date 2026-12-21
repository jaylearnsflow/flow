import numpy as np


def calculate_dot_product(a, b):
    """Calculate the dot product of two vectors."""
    return np.dot(a, b)


def cosine_similarity(a, b):
    """Calculate cosine similarity between two vectors."""
    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors.")

    return np.dot(a, b) / denominator


def main():
    a = np.array([2, 3])
    b = np.array([4, 5])

    print("Vector A:", a)
    print("Vector B:", b)

    print("Dot Product:", calculate_dot_product(a, b))
    print("Cosine Similarity:", cosine_similarity(a, b))


if __name__ == "__main__":
    main()
