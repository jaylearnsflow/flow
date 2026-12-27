"""Task 2: Fit y = mx + b using gradient descent; compare learning rates."""
import numpy as np
import matplotlib.pyplot as plt

# Small, centered dataset: the target relationship is y = 2x + 3.
x = np.array([-2.0, -1.0, 0.0, 1.0, 2.0])
y = 2.0 * x + 3.0

learning_rates = [0.001, 0.1, 1.0]
iterations = 100

plt.figure(figsize=(9, 5))

for lr in learning_rates:
    m, b = 0.0, 0.0
    losses = []

    for _ in range(iterations):
        predictions = m * x + b
        errors = predictions - y

        # Mean squared error and its gradients.
        loss = np.mean(errors ** 2)
        dm = 2 * np.mean(errors * x)
        db = 2 * np.mean(errors)

        losses.append(loss)

        # Simultaneous parameter update.
        m -= lr * dm
        b -= lr * db

    final_loss = np.mean((m * x + b - y) ** 2)
    print(
        f"lr={lr:<5} | m={m: .6f} | b={b: .6f} "
        f"| final loss={final_loss:.8f}"
    )

    # Clip only the displayed values so a diverging run remains plottable.
    display_losses = np.minimum(losses, 1e8)
    plt.plot(range(1, iterations + 1), display_losses, label=f"lr={lr}")

plt.title("Gradient descent: learning-rate comparison")
plt.xlabel("Iteration")
plt.ylabel("Mean squared error (display capped at 1e8)")
plt.yscale("log")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("day5_loss_curves.png", dpi=150)
plt.show()

# Plot fitted line for the stable learning rate (0.1).
m, b = 0.0, 0.0
lr = 0.1
for _ in range(iterations):
    errors = m * x + b - y
    dm = 2 * np.mean(errors * x)
    db = 2 * np.mean(errors)
    m -= lr * dm
    b -= lr * db

plt.figure(figsize=(7, 5))
plt.scatter(x, y, label="Training data")
x_line = np.linspace(x.min(), x.max(), 100)
plt.plot(x_line, m * x_line + b, label=f"Learned: y={m:.2f}x+{b:.2f}")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Linear regression fitted with gradient descent")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("day5_linear_fit.png", dpi=150)
plt.show()
