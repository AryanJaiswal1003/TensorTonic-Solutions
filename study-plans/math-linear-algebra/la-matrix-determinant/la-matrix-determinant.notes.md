## **Matrix Determinant**



- **Core Concept.** For a square $n \times n$ matrix $\mathbf{A}$, the **determinant** is a scalar that equals zero if $\mathbf{A}$ is singular (not invertible) and otherwise gives the **signed volume scaling factor** of the linear transformation represented by $\mathbf{A}$.
- **Sample Input.** `A = [[1, 2], [3, 4]]`
- **Target Output.** `-2.0` ($1.0 \times 4.0 - 2.0 \times 3.0 = -2.0$)



---
### **Your Implementation Breakdown**



- **Explicit **`np.float64`** Conversion.** `np.array(A, dtype=np.float64)` ensures integer inputs from `-100` to `100` are converted to double-precision floats before numerical decomposition.



- **Using **`np.linalg.det(arr)`**.** Computes the determinant numerically using LU factorization (with partial pivoting) rather than naive recursive cofactor expansion, avoiding exponential blow-up for larger matrices (up to `50 x 50` in this problem).



- **Return Type (**`float(determinant)`**).** Converts NumPy's floating-point scalar result into a native Python `float` to satisfy the function signature.



---
### **Mathematical Definition &amp; Key Properties**



For a $2 \times 2$ matrix $\mathbf{A} = \begin{pmatrix} a &amp; b \\ c &amp; d \end{pmatrix}$:

$$\det(\mathbf{A}) = ad - bc$$



- **Geometric Intuition:** In 2D, $\vert{}\det(\mathbf{A})\vert{}$ is the area of the parallelogram formed by transforming the unit square (area $1$). The sign indicates orientation: positive preserves orientation, while negative flips/reflects orientation.



- **Invertibility &amp; Singularity:** A square matrix $\mathbf{A}$ is invertible (non-singular) if and only if $\det(\mathbf{A}) \neq 0$. If $\det(\mathbf{A}) = 0$, the columns/rows are linearly dependent and volume collapses to $0$.



- **Multiplicativity &amp; Transpose:** $\det(\mathbf{AB}) = \det(\mathbf{A})\det(\mathbf{B})$ and $\det(\mathbf{A}^T) = \det(\mathbf{A})$.



---

- **Time Complexity:** $O(n^3)$ — dominated by LU decomposition in `np.linalg.det`.
- **Space Complexity:** $O(n^2)$ — stores the `float64` matrix and working arrays for factorization.