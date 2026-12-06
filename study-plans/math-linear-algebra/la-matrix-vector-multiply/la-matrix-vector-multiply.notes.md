## **Matrix-Vector Multiplication**



- **Core Concept.** Given an $m \times n$ matrix $\mathbf{A}$ and a vector $\mathbf{x}$ of length $n$, the product $\mathbf{y} = \mathbf{A}\mathbf{x}$ produces a vector $\mathbf{y}$ of length $m$. Each entry $y_i$ is the dot product of row $i$ of $\mathbf{A}$ with $\mathbf{x}$.
- **Sample Input.** `A = [[1, 2, 3], [4, 5, 6]]` (shape `(2, 3)`) and `x = [1, 0, -1]` (shape `(3,)`)
- **Target Output.** `[-2.0, -2.0]` (1D `float64` array of shape `(2,)`)
![null](https://encrypted-tbn0.gstatic.com/licensed-image?q=tbn:ANd9GcRJQ-xCPTtQ6BiJYP1oBA7l59gVugcmnyxRUiMSW6-NIHRbq0_4mJJE8p4uoCVrUCZs-K27CqdI1fv8inU)


---
### **Your Implementation Breakdown**



- **Explicit **`float`** Conversion.** `np.array(A, dtype=float)` and `np.array(x, dtype=float)` convert both Python lists into `float64` NumPy arrays so arithmetic matches the required output dtype even when inputs are integers.



- **Using **`np.dot(arr_A, arr_x)`**.** When the first argument is 2D (`(m, n)`) and the second is 1D (`(n,)`), `np.dot` takes the inner product of each row of `arr_A` with `arr_x`, returning a 1D array of shape `(m,)`.



- **Modern Alternative (**`@`** operator).** In modern NumPy code, `arr_A @ arr_x` (or `np.matmul(arr_A, arr_x)`) performs the exact same matrix-vector contraction and is often preferred for readability because `@` is strictly dedicated to matrix/tensor multiplication rather than overloaded across 1D/higher-D conventions.



---
### **Mathematical Definition &amp; Complexity**



For an $m \times n$ matrix $\mathbf{A}$ and vector $\mathbf{x} \in \mathbb{R}^n$, the $i$-th component of $\mathbf{y} = \mathbf{A}\mathbf{x}$ ($i = 1, \dots, m$) is:

$y_i = \sum_{j=1}^{n} A_{ij} x_j$

- **Geometric Intuition.** $\mathbf{A}\mathbf{x}$ applies a linear transformation to $\mathbf{x}$—scaling, rotating, shearing, or projecting the vector into an $m$-dimensional output space—and can also be viewed as a linear combination of the columns of $\mathbf{A}$ weighted by the entries of $\mathbf{x}$.
- **Time Complexity:** $O(m \cdot n)$ — computes $m$ dot products, each involving $n$ multiplications and additions.
- **Space Complexity:** $O(m \cdot n)$ — allocates the `float64` array for `arr_A` (plus $O(n)$ for `arr_x` and $O(m)$ for the output vector).