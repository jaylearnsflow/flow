# Day 5 — Hand derivations

## 1. Sigmoid derivative

Start with:

\[
\sigma(z) = \frac{1}{1+e^{-z}} = (1+e^{-z})^{-1}
\]

Apply the chain rule:

\[
\sigma'(z)=-(1+e^{-z})^{-2}(-e^{-z})
=\frac{e^{-z}}{(1+e^{-z})^2}
\]

Since \(\sigma(z)=1/(1+e^{-z})\), and
\(1-\sigma(z)=e^{-z}/(1+e^{-z})\):

\[
\boxed{\sigma'(z)=\sigma(z)(1-\sigma(z))}
\]

## 2. Softmax + cross-entropy derivative

Softmax:

\[
p_i=\frac{e^{z_i}}{\sum_j e^{z_j}}
\]

Cross-entropy for one-hot targets:

\[
L=-\sum_i y_i\log(p_i)
\]

Using the chain rule and simplifying the softmax Jacobian with
cross-entropy gives:

\[
\boxed{\frac{\partial L}{\partial z_i}=p_i-y_i}
\]

Here \(p_i\) is the predicted probability and \(y_i\) is the one-hot
target value.

## 3. Learning-rate experiment

- `0.001`: small updates; loss usually decreases slowly.
- `0.1`: for this centered dataset, updates converge quickly.
- `1.0`: updates are too large for this setup; loss diverges.

The exact behavior depends on the data scale and loss surface.
