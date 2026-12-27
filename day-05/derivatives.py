"""Task 3: Sigmoid and softmax + cross-entropy derivatives."""
import numpy as np


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


def sigmoid_derivative(z):
    # If s = sigmoid(z), then ds/dz = s * (1 - s).
    s = sigmoid(z)
    return s * (1.0 - s)


def softmax(z):
    # Subtract max(z) for numerical stability.
    shifted = z - np.max(z)
    exp_values = np.exp(shifted)
    return exp_values / np.sum(exp_values)


def softmax_cross_entropy_gradient(logits, targets):
    """Gradient of softmax + cross-entropy w.r.t. logits.

    targets is a one-hot vector, e.g. [0, 1, 0].
    """
    probabilities = softmax(logits)
    return probabilities - targets


if __name__ == "__main__":
    z = 0.7
    print("Sigmoid derivative")
    print(f"z={z}, sigmoid(z)={sigmoid(z):.6f}")
    print(f"sigmoid'(z)={sigmoid_derivative(z):.6f}")

    logits = np.array([2.0, 1.0, 0.1])
    targets = np.array([1.0, 0.0, 0.0])
    probabilities = softmax(logits)
    gradient = softmax_cross_entropy_gradient(logits, targets)

    print("\nSoftmax + cross-entropy")
    print("Probabilities:", np.round(probabilities, 6))
    print("Targets:      ", targets)
    print("Gradient:     ", np.round(gradient, 6))
