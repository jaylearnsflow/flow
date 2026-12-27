"""Task 1: Gradient descent on L(w) = w^2."""
w = 5.0
learning_rate = 0.1
iterations = 100

for step in range(iterations):
    gradient = 2 * w
    w = w - learning_rate * gradient

    if (step + 1) % 10 == 0:
        loss = w ** 2
        print(f"Step {step + 1:3d} | weight={w:.8f} | loss={loss:.10f}")

print(f"\nFinal weight: {w:.10f}")
print(f"Final loss:   {w ** 2:.12f}")
