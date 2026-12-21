
import numpy as np


def calculate_eigen(matrix):
    eigenvalues, eigenvectors = np.linalg.eig(matrix)
    return eigenvalues, eigenvectors


def main():
    matrix = np.array([
        [2, 0],
        [0, 3]
    ])

    eigenvalues, eigenvectors = calculate_eigen(matrix)

    print("Matrix:")
    print(matrix)

    print("\nEigenvalues:")
    print(eigenvalues)

    print("\nEigenvectors:")
    print(eigenvectors)

    # Verify Av = lambda*v
    for i, eigenvalue in enumerate(eigenvalues):
        vector = eigenvectors[:, i]

        left = matrix @ vector
        right = eigenvalue * vector

        print(f"\nVerification {i + 1}:")
        print("Av:", left)
        print("lambda*v:", right)
        print("Valid:", np.allclose(left, right))


if __name__ == "__main__":
    main()
