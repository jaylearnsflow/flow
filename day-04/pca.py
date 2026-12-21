
import numpy as np
import matplotlib.pyplot as plt


def generate_dataset(n_samples=500):
    """Generate a correlated 3D dataset."""

    rng = np.random.default_rng(42)

    x = rng.normal(0, 1, n_samples)
    y = rng.normal(0, 1, n_samples)

    feature_1 = x
    feature_2 = 2 * x + 0.5 * y + rng.normal(0, 0.2, n_samples)
    feature_3 = -x + y + rng.normal(0, 0.2, n_samples)

    return np.column_stack([
        feature_1,
        feature_2,
        feature_3
    ])


def perform_pca(X, n_components=2):
    """Perform PCA using Singular Value Decomposition."""

    # Step 1: Center the dataset
    X_centered = X - np.mean(X, axis=0)

    # Step 2: Apply SVD
    U, S, VT = np.linalg.svd(
        X_centered,
        full_matrices=False
    )

    # Step 3: Select principal components
    components = VT[:n_components].T

    # Step 4: Project data into lower dimensions
    X_projected = X_centered @ components

    # Step 5: Calculate explained variance ratio
    explained_variance = S**2 / (len(X) - 1)

    explained_variance_ratio = (
        explained_variance / explained_variance.sum()
    )

    return (
        X_projected,
        components,
        explained_variance_ratio
    )


def main():
    # Generate original dataset
    X = generate_dataset()

    print("Original Dataset Shape:", X.shape)

    # Apply PCA
    X_projected, components, variance_ratio = perform_pca(
        X,
        n_components=2
    )

    print("\nPrincipal Components:")
    print(components)

    print("\nProjected Dataset Shape:", X_projected.shape)

    print("\nExplained Variance Ratio:")
    print(variance_ratio[:2])

    print(
        "\nTotal Variance Retained:",
        variance_ratio[:2].sum() * 100,
        "%"
    )

    # Visualize projected dataset
    plt.figure(figsize=(9, 6))

    plt.scatter(
        X_projected[:, 0],
        X_projected[:, 1],
        alpha=0.6
    )

    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")
    plt.title("PCA: 3D Dataset Projected into 2D")

    plt.grid(True)
    plt.tight_layout()
    plt.savefig("day-04/pca_result.png")
    plt.show()


if __name__ == "__main__":
    main()
