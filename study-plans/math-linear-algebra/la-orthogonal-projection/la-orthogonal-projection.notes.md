## **Orthogonal Projection Matrix (**,$P$,**)**



- **Mathematical Formula:** Given an $m \times n$ matrix $A$ ($m \ge n$) with linearly independent columns (full column rank), the matrix that projects any vector $b \in \mathbb{R}^m$ orthogonally onto $\text{Col}(A)$ is:

$$P = A(A^T A)^{-1} A^T$$
- **Key Algebraic Properties of **$P$**:**

- **Symmetric (**$P^T = P$**):** Because $(A^T A)^{-1}$ is symmetric, transposing $P$ returns $P$ itself.
- **Idempotent (**$P^2 = P$**):** Projecting a vector twice onto the same subspace leaves it unchanged after the first projection ($P(Pb) = Pb$).
- **Shape &amp; Rank:** $P$ is always square of shape $(m, m)$, regardless of the number of columns $n$, and $\text{rank}(P) = \text{trace}(P) = n$.



- **Connection to Single-Vector Projection:** When $A$ has a single column ($n = 1$, so $A = v$), $A^T A = v \cdot v$ is a scalar and $P = \frac{v v^T}{v \cdot v}$, which reproduces $\text{proj}_v(u) = Pu$ from the 1D case.



- **Why **`np.linalg.solve(A.T @ A, A.T)`**?**
- Forming `X = np.linalg.solve(G, mat_A.T)` avoids explicitly inverting the Gram matrix $G = A^T A$, giving better numerical stability and speed. (In production code for ill-conditioned matrices, QR decomposition $A = QR$ simplifies this further to $P = QQ^T$ without squaring the condition number via $A^T A$.)