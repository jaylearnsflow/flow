# Day 5 — Hand Derivations

## 1. Sigmoid Derivative

Start with the sigmoid function:

σ(z) = 1 / (1 + e⁻ᶻ) = (1 + e⁻ᶻ)⁻¹

**Apply the chain rule:**

σ'(z) = -(1 + e⁻ᶻ)⁻²(-e⁻ᶻ)

Simplifying:

σ'(z) = e⁻ᶻ / (1 + e⁻ᶻ)²

Since:

σ(z) = 1 / (1 + e⁻ᶻ)

And:

1 - σ(z) = e⁻ᶻ / (1 + e⁻ᶻ)

Therefore:

σ'(z) = σ(z)(1 - σ(z))

## 2. Softmax + Cross-Entropy Derivative

**Softmax function:**

pᵢ = eᶻⁱ / ∑ⱼ eᶻʲ

**Cross-entropy for one-hot targets:**

L = -∑ᵢ yᵢ log(pᵢ)


Using the chain rule and simplifying the softmax Jacobian with cross-entropy:

∂L / ∂zᵢ = pᵢ - yᵢ


Where:
- pᵢ = predicted probability.
- yᵢ = actual one-hot target.
- zᵢ = input score to softmax.

**Key takeaway:** The combined softmax and cross-entropy derivative simplifies to predicted probability minus actual target.
