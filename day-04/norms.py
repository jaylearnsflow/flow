import numpy as np


def calculate_norms(vector):
    return {
        "L1": np.linalg.norm(vector, ord=1),
        "L2": np.linalg.norm(vector, ord=2),
        "L infinity": np.linalg.norm(vector, ord=np.inf)
    }


def main():
    vector = np.array([3, -4, 2])

    print("Vector:", vector)

    for name, value in calculate_norms(vector).items():
        print(f"{name} Norm: {value:.4f}")


if __name__ == "__main__":
    main()
