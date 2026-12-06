## **Euclidean Distance**


#### **1. Mathematical Definition**



Euclidean distance measures the straight-line distance between two points $\mathbf{x}$ and $\mathbf{y}$ in $N$-dimensional Euclidean space:

$$d(\mathbf{x}, \mathbf{y}) = \sqrt{\sum_{i=1}^{N} (x_i - y_i)^2} = \Vert{}\mathbf{x} - \mathbf{y}\Vert{}_2$$

- **Geometric intuition:** In 2D or 3D, this is a direct application of the Pythagorean theorem.
- **L2 Norm connection:** The Euclidean distance between two vectors is identical to the **L2 norm** (magnitude) of their difference vector ($\mathbf{x} - \mathbf{y}$).



---
#### **2. Key Implementation Details**



- **Vectorization (**`arr_x - arr_y`**):** Subtracting two NumPy arrays performs element-wise subtraction in compiled C code, which is significantly faster and cleaner than iterating with a Python `for` loop.
- **Explicit **`dtype=float`**:** Ensures consistent floating-point precision during subtraction and squaring, even if the input lists contain integers.
- **Using **`np.linalg.norm()`**:** Instead of manually writing `np.sqrt(np.sum(vec_diff ** 2))`, `np.linalg.norm()` computes the L2 norm directly and includes numerical stability optimizations to prevent overflow/underflow on extreme values.
- **Type Casting (**`float(...)`**):** NumPy operations return scalar types like `np.float64`. Wrapping the result in `float()` satisfies type-hint contracts and ensures compatibility with standard Python serialization (e.g., JSON).



---
#### **3. Complexity Analysis**



- **Time Complexity:** $O(N)$, where $N$ is the length of the vectors (each coordinate is visited once for subtraction and squaring).
- **Space Complexity:** $O(N)$ to store the converted NumPy arrays and the intermediate difference vector.