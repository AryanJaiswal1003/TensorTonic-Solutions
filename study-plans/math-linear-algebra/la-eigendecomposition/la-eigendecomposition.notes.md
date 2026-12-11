An eigenvector $\mathbf{v}_i$ of a square matrix $\mathbf{A}$ is a non-zero vector whose direction stays on the same span after the linear transformation $\mathbf{A}\mathbf{v}_i = \lambda_i \mathbf{v}_i$, scaled (or flipped if $\lambda_i &lt; 0$) by its eigenvalue $\lambda_i$.


![null](https://encrypted-tbn1.gstatic.com/licensed-image?q=tbn:ANd9GcQW6DirmwSQwq1wVOAW4X9MmrNojG-7HWfDTSIqLKr9uHaInTl6_tOsO6nxU5B2l9RF-ky5eXUvCP4WHJ0)


---
#### **Key Implementation Details**

- **Column-major eigenvector convention:** `np.linalg.eig` returns `eigenvectors` where `eigenvectors[:, i]` is the eigenvector paired with `eigenvalues[i]`—not `eigenvectors[i]`.



- **Sorting by magnitude:** `np.argsort(np.abs(eigenvalues))[::-1]` orders by $\vert{}\lambda_i\vert{}$ descending rather than raw signed value (for example, $-5$ comes before $3$ because $\vert{}-5\vert{} = 5 &gt; 3$).



- **Column-wise normalization:** Passing `axis=0` to `np.linalg.norm` computes the Euclidean norm of each column independently, returning shape `(n,)`. Broadcasting divides each column by its own norm.



- **Slicing symmetry:** `eigenvalues[idx]` reorders the 1D eigenvalue array, while `eigenvectors[:, idx]` reorders the columns of the 2D eigenvector matrix so eigenpair alignment is preserved.



---
#### **Edge Cases &amp; Gotchas**

- **Complex eigenvalues/eigenvectors:** Even when `arr` has `dtype=np.float64`, `np.linalg.eig` can return `complex128` arrays if eigenvalues are complex. For the real-eigenvalue inputs in this problem, `eigenvalues` and `eigenvectors` remain `float64`.



- **Sign ambiguity of eigenvectors:** If $\mathbf{v}$ is a unit eigenvector, $-\mathbf{v}$ is also a valid unit eigenvector for the same $\lambda$. Both pass eigenvalue/eigenvector checks, though exact list equality in tests may depend on solver sign conventions.



- **Symmetric vs. general matrices:** `np.linalg.eig` works for general diagonalizable matrices, whereas `np.linalg.eigh` is specialized for symmetric/Hermitian matrices and guarantees real eigenvalues and orthogonal eigenvectors.