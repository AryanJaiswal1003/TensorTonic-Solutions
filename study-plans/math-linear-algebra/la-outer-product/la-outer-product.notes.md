## **Outer Product**



- **Core Concept.** Given two 1D vectors $\mathbf{u}$ of length $m$ and $\mathbf{v}$ of length $n$, their outer product produces an $m \times n$ matrix $\mathbf{M}$ where each entry is the product of one element from $\mathbf{u}$ (row index $i$) and one element from $\mathbf{v}$ (column index $j$).
- **Sample Input.** `u = [1, 2, 3]` (length $3$) and `v = [4, 5]` (length $2$)
- **Target Output.** `[[4.0, 5.0], [8.0, 10.0], [12.0, 15.0]]` (shape `(3, 2)` as a `np.float64` array)—each row $i$ is the entire vector $\mathbf{v}$ scaled by $u_i$.



---
### **Your Implementation Breakdown**



- **Explicit **`np.float64`** Dtype.** `np.array(..., dtype=np.float64)` guarantees that integer inputs (like `[1, 2, 3]`) are promoted to 64-bit floating-point values matching the required return type.



- **Using **`np.outer(arr_u, arr_v)`**.** Flattens inputs if needed and forms every pairwise product across the first vector (rows) and second vector (columns). Note that `np.outer` always returns a 2D array of shape `(len(u), len(v))`.



- **Broadcasting Alternative.** You can get the same result with `arr_u[:, None] * arr_v[None, :]` (or `arr_u[:, np.newaxis] * arr_v`), which scales each row of `v` by the corresponding entry of `u` via NumPy broadcasting.



---
### **Mathematical Definition &amp; Complexity**



For $\mathbf{u} \in \mathbb{R}^m$ and $\mathbf{v} \in \mathbb{R}^n$, the outer product is written $\mathbf{M} = \mathbf{u} \otimes \mathbf{v} = \mathbf{u}\mathbf{v}^T$, with entries ($0 \le i &lt; m$, $0 \le j &lt; n$):

$$M_{ij} = u_i v_j$$

- **Rank-1 Structure.** Unlike the dot product (which contracts two vectors of equal length into a scalar), the outer product of two nonzero vectors always produces a **rank-1 matrix** of shape $(m, n)$—every row is a scalar multiple of $\mathbf{v}^T$, and every column is a scalar multiple of $\mathbf{u}$.



- **Time Complexity:** $O(m \cdot n)$ — computes $m \cdot n$ pairwise multiplications.
- **Space Complexity:** $O(m \cdot n)$ — stores the resulting $(m, n)$ `float64` matrix (plus $O(m + n)$ for the converted 1D input arrays).