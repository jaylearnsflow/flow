import numpy as np
import matplotlib.pyplot as plt

# Experiment configuration
population_size = 100_000
sample_size = 30
num_samples = 10_000

# Generate a uniform population
population = np.random.uniform(
    0, 1, population_size
)

# Calculate means of repeated random samples
sample_means = np.array([
    np.mean(np.random.choice(population, sample_size))
    for _ in range(num_samples)
])

# Theoretical values
population_mean = 0.5
theoretical_std = np.sqrt(1 / (12 * sample_size))

# Experimental values
experimental_mean = np.mean(sample_means)
experimental_std = np.std(sample_means)

print("Population mean:", population_mean)
print("Sample means average:", experimental_mean)
print("Theoretical standard error:", theoretical_std)
print("Experimental standard deviation:", experimental_std)

# Plot the sampling distribution
plt.hist(
    sample_means,
    bins=50,
    density=True,
    alpha=0.7,
    edgecolor="black"
)

plt.axvline(
    population_mean,
    linestyle="--",
    label="Population mean"
)

plt.title("Central Limit Theorem Simulation")
plt.xlabel("Sample Mean")
plt.ylabel("Density")
plt.legend()
plt.savefig("clt_simulation.png", dpi=150)
plt.show()
