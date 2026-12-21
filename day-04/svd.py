
import numpy as np


def perform_svd(matrix):
    U, S, VT = np.linalg.svd(
        matrix,
        full_matrices=False
    )

    return U, S, VT


def main():
    matrix = np.array([
        [1, 2],
        [3, 4],
        [5, 6]
    ], dtype=float)

    U, S, VT = perform_svd(matrix)

    print("Original Matrix:")
    print(matrix)

    print("\nU:")
    print(U)

    print("\nSingular Values:")
    print(S)

    print("\nV Transpose:")
    print(VT)

    reconstructed = U @ np.diag(S) @ VT

    print("\nReconstructed Matrix:")
    print(reconstructed)

    print("\nReconstruction Successful:",
          np.allclose(matrix, reconstructed))


if __name__ == "__main__":
    main()
