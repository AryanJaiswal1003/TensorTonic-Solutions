## **Matrix Trace**



- **Core Concept.** The **trace** of an $n \times n$ square matrix $\mathbf{A}$ is the sum of its main diagonal elements (top-left to bottom-right).
- **Sample Input.** `A = [[1, 2], [3, 4]]`
- **Target Output.** `5.0` ($1.0 + 4.0 = 5.0$)
![Main diagonal and trace intuition, AI generated](https://encrypted-tbn0.gstatic.com/licensed-image?q=tbn:ANd9GcSy9CuCosIfLhGMOxOiFhJJKx8hF9wP1eCRwneKgh0orQhgTIxWSODh8nBvwmuYmT-f5P0YdwjVkwSPMrY)


---
### **Your Implementation Breakdown**



- **Array Conversion (**`arr = np.array(A, dtype=float)`**).** Converts the input list into a floating-point NumPy array without mutating `A`.



- **Diagonal Loop (**`for i in range(shape): trace += arr[i, i]`**).** Steps along `i = 0, 1, ..., n-1` and accumulates each main diagonal element `arr[i, i]`.



- **Edge-Case Note (**`arr.shape[1]`**).** Using `arr.shape[1]` assumes `A` is a non-empty square matrix (`n x n`). For a general $m \times n$ matrix, the main diagonal runs up to `min(arr.shape)`, and using `np.trace(arr)` (or `np.sum(np.diag(arr))`) handles built-in diagonal extraction directly.



- **Return Type (**`float(trace)`**).** Ensures the final value is a Python `float` rather than an `int` or `np.float64`.



---
### **Mathematical Definition &amp; Complexity**



For an $n \times n$ matrix $\mathbf{A}$, the trace is defined as:

$$\operatorname{tr}(\mathbf{A}) = \sum_{i=1}^{n} A_{ii} = A_{11} + A_{22} + \dots + A_{nn}$$



- **Key Properties.**

- **Linearity:** $\operatorname{tr}(\mathbf{A} + \mathbf{B}) = \operatorname{tr}(\mathbf{A}) + \operatorname{tr}(\mathbf{B})$ and $\operatorname{tr}(c\mathbf{A}) = c\operatorname{tr}(\mathbf{A})$.
- **Transpose &amp; Cyclic Invariance:** $\operatorname{tr}(\mathbf{A}^T) = \operatorname{tr}(\mathbf{A})$, and $\operatorname{tr}(\mathbf{AB}) = \operatorname{tr}(\mathbf{BA})$ (even when $\mathbf{A}$ and $\mathbf{B}$ are rectangular with compatible products $\mathbf{AB}$ and $\mathbf{BA}$).
- **Eigenvalue Connection:** $\operatorname{tr}(\mathbf{A}) = \sum_{i=1}^{n} \lambda_i$, where $\lambda_i$ are the eigenvalues of $\mathbf{A}$ (counted with multiplicity).
- **Machine Learning Uses:** Appears in total variance of a covariance matrix ($\operatorname{tr}(\mathbf{\Sigma})$), squared Frobenius norm ($\Vert{}\mathbf{A}\Vert{}_F^2 = \operatorname{tr}(\mathbf{A}^T\mathbf{A})$), and matrix trace derivatives.



---

- **Time Complexity:** $O(n)$ — accesses and sums $n$ diagonal elements (compared to $O(n^3)$ for matrix multiplication, determinant, or eigen decomposition).
- **Space Complexity:** $O(1)$ extra space for the accumulator variable (beyond the $O(n^2)$ array representation of `arr`).