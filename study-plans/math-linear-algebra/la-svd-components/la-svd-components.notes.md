## **Singular Value Decomposition (SVD)**



- **Mathematical Factorization:** Unlike eigen decomposition (which requires square matrices), SVD exists for **any** $m \times n$ matrix $A$:

$$A = U \Sigma V^T$$

- $U$** (Left Singular Vectors):** Orthogonal columns spanning the column space (first $r$ columns) and left null space.
- $\Sigma$** (Singular Values):** Non-negative real values sorted in descending order ($\sigma_1 \ge \sigma_2 \ge \dots \ge 0$), equal to $\sqrt{\lambda_i(A^T A)}$.
- $V^T$** (Right Singular Vectors):** Orthogonal rows spanning the row space (first $r$ rows) and null space.



- **Geometric Action:** Any linear transformation $A$ acts on a vector in three steps:

1. Rotate/reflect in the input space ($V^T$).
2. Stretch/shrink along orthogonal axes ($\Sigma$).
3. Rotate/reflect in the output space ($U$).



- **Why **`full_matrices=False`** (Economy SVD)?**



- Full SVD returns $U$ as $(m, m)$ and $V^T$ as $(n, n)$, which includes redundant basis vectors paired with zero singular values when $m \neq n$.



- Setting `full_matrices=False` truncates the outer dimensions to $k = \min(m, n)$, returning $U$ as $(m, k)$ and $V^T$ as $(k, n)$ —saving memory and computation while still allowing exact reconstruction.



- **Reconstructing **$A$** from NumPy Output:** Because `np.linalg.svd` returns `s` as a 1D vector rather than a 2D diagonal matrix, reconstruct $A$ using:



```
A_reconstructed = U @ np.diag(s) @ Vt
```



---

- **Core Applications:**

- **Low-Rank Approximation (Eckart–Young Theorem):** Keeping only the top $k$ singular values ($U_{[:, :k]} \text{diag}(s_{[:k]}) V^T_{[:k, :]}$) yields the optimal rank-$k$ approximation for image compression and recommender systems.
- **Moore–Penrose Pseudoinverse:** Computed via $A^+ = V \Sigma^+ U^T$ by inverting only the non-zero singular values.
- **Principal Component Analysis (PCA):** Applying SVD to a mean-centered data matrix directly yields the principal directions ($V^T$) and variance scaling ($s$).