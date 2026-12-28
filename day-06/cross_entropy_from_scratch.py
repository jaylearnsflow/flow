import numpy as np

# Actual token: cat
y_true = np.array([1, 0, 0])

# Model's predicted probabilities
y_pred = np.array([0.7, 0.2, 0.1])

# Calculate cross-entropy loss
loss = -np.sum(y_true * np.log(y_pred))

print("Cross-Entropy Loss:", loss)