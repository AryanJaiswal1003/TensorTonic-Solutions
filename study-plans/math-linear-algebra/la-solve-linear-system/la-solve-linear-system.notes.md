## **Solving Linear Systems (**,$Ax = b$,**)**



- **Mathematical Goal:** Given an invertible $n \times n$ coefficient matrix $A$ and a constant vector $b$ of length $n$, find the unique vector $x$ such that $Ax = b$.



- **Why **`np.linalg.solve(A, b)`** over **`np.linalg.inv(A) @ b`**?**

- **Numerical Stability:** Explicitly computing a matrix inverse ($A^{-1}$) amplifies floating-point rounding errors, especially if $A$ is ill-conditioned (nearly singular).
- **Computational Efficiency:** `np.linalg.solve` uses **LU decomposition** with partial pivoting under the hood. Solving via LU factorization requires roughly $\frac{2}{3}n^3$ floating-point operations, whereas inverting a matrix and multiplying takes roughly $2n^3$ operations (~3× slower).



- **Data Type (**`np.float64`**):** Casting inputs to 64-bit floats (`dtype=np.float64`) ensures double-precision arithmetic during elimination and guarantees the returned array matches standard scientific computing expectations.



- **Requirements for a Unique Solution:**

- $A$ must be **square** ($n \times n$).
- $A$ must be **invertible** (full rank, $\det(A) \neq 0$). If $A$ is singular or non-square, `np.linalg.solve` will raise a `LinAlgError`.