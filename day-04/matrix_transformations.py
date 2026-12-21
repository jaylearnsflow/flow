import numpy as np


def transform_vector(matrix, vector):
    return matrix @ vector


def main():
    vector = np.array([2, 1])

    transformations = {
        "Scaling": np.array([
            [2, 0],
            [0, 3]
        ]),

        "Rotation (90 degrees)": np.array([
            [0, -1],
            [1, 0]
        ]),

        "Reflection across x-axis": np.array([
            [1, 0],
            [0, -1]
        ]),

        "Shearing": np.array([
            [1, 1],
            [0, 1]
        ])
    }

    print("Original Vector:", vector)

    for name, matrix in transformations.items():
        result = transform_vector(matrix, vector)

        print(f"\n{name}:")
        print(result)


if __name__ == "__main__":
    main()
