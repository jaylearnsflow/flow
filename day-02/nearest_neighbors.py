
import numpy as np

# Generate 10,000 random vectors, each with 128 dimensions
vectors = np.random.rand(10_000, 128)

# Choose the first vector as our query
query = vectors[0]

# Normalize all vectors
normalized = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)

# Normalize query
normalized_query = query / np.linalg.norm(query)

# Calculate similarity against all 10,000 vectors
similarities = normalized @ normalized_query

# Get top 5 indices (excluding the query itself)
top_5 = np.argsort(similarities)[-6:-1][::-1]

print("Top 5 nearest neighbors:", top_5)
print("Similarity scores:", similarities[top_5])
