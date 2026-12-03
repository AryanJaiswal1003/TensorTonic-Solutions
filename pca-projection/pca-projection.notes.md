### **Short Study Notes: PCA Projection**

- **Goal:** Reduce dimensionality from $d$ features down to $k$ principal components while preserving the maximum possible variance (spread) in the data.



- **Step 1 — Centering (**$X_c$**):** Subtracting the column means shifts the dataset's center of gravity to the origin $(0,0)$ without changing its shape. PCA requires centered data so covariance reflects true variance around the mean.



- **Step 2 — Sample Covariance (**$C$**):**

$$C = \frac{1}{N - 1} X_c^T X_c$$

Produces a symmetric $d \times d$ matrix where diagonal entries are feature variances and off-diagonal entries are feature covariances. Dividing by $N - 1$ gives an unbiased sample estimate.



- **Step 3 — Eigendecomposition:**

- **Eigenvectors** represent the orthogonal directions (axes) of the new feature space.
- **Eigenvalues** represent the magnitude of variance along each corresponding eigenvector.
- `np.linalg.eigh` is preferred over `eig` because covariance matrices are symmetric—it is faster, guarantees real numbers, and returns eigenvalues in ascending order (requiring `[::-1]` to reverse).



- **Step 4 — Projection (**$X_{\text{proj}}$**):** Multiplying $X_c \cdot W$ (where $W$ holds the top $k$ eigenvectors as columns) maps each $d$-dimensional sample onto the $k$-dimensional subspace.