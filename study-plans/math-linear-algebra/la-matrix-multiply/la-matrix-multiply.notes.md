## **Matrix Multiplication**



- **Core Concept.** Given a matrix $\mathbf{A}$ of shape $(m, k)$ and a matrix $\mathbf{B}$ of shape $(k, n)$, their matrix product $\mathbf{C} = \mathbf{AB}$ has shape $(m, n)$. Each entry $C_{ij}$ is the dot product of row $i$ of $\mathbf{A}$ with column $j$ of $\mathbf{B}$.
- **Sample Input.** `A = [[1, 2], [3, 4]]` (shape `(2, 2)`) and `B = [[5, 6], [7, 8]]` (shape `(2, 2)`)
- **Target Output.** `[[19.0, 22.0], [43.0, 50.0]]` (shape `(2, 2)` as a `float64` NumPy array)



---
### **Your Implementation Breakdown**



- **Explicit **`float`** Conversion.** `np.array(A, dtype=float)` and `np.array(B, dtype=float)` convert both Python lists into `float64` NumPy arrays so results always use floating-point precision even when inputs contain integers.



- **Inner Dimension Contraction (**`np.dot(arr_A, arr_B)`**).** For 2D arrays, `np.dot` contracts the last axis of `arr_A` (size $k$) with the second-to-last axis of `arr_B` (size $k$), producing a 2D `float64` array of shape `(m, n)`.



- **Alternative Operator (**`@`**).** `arr_A @ arr_B` (or `np.matmul(arr_A, arr_B)`) computes the same 2D matrix product and is the standard modern Python operator for matrix multiplication.



---
### **Mathematical Definition &amp; Complexity**



For $\mathbf{A} \in \mathbb{R}^{m \times k}$ and $\mathbf{B} \in \mathbb{R}^{k \times n}$, each element $C_{ij}$ ($1 \le i \le m$, $1 \le j \le n$) of $\mathbf{C} = \mathbf{AB}$ is:

$$C_{ij} = \sum_{\ell=1}^{k} A_{i\ell} B_{\ell j}$$

- **Shape Rule &amp; Non-Commutativity.** The inner dimensions must match ($(m, k) \times (k, n) \to (m, n)$), and matrix multiplication is generally **not commutative** ($\mathbf{AB} \neq \mathbf{BA}$).



- **Time Complexity:** $O(m \cdot k \cdot n)$ — computes $m \cdot n$ entries, each requiring $k$ multiplications and additions.



- **Space Complexity:** $O(m \cdot k + k \cdot n + m \cdot n)$ to store the converted input arrays and the $(m, n)$ output matrix.