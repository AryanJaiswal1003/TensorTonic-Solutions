## **Manhattan Distance (**,$L_1$,** Distance)**


#### **1. Mathematical Definition**



Manhattan distance (also known as **city-block** or $L_1$** distance**) measures the sum of the absolute differences between corresponding coordinates of two vectors $\mathbf{x}$ and $\mathbf{y}$ in $N$-dimensional space:

$$d_1(\mathbf{x}, \mathbf{y}) = \sum_{i=1}^{N} \vert{}x_i - y_i\vert{} = \Vert{}\mathbf{x} - \mathbf{y}\Vert{}_1$$

- **Geometric intuition:** Imagine navigating a city grid (like Manhattan) where you can only travel horizontally or vertically along blocks rather than cutting diagonally across buildings.
- **L1 norm connection:** It equals the $L_1$** norm** of the difference vector ($\mathbf{x} - \mathbf{y}$).



---
#### **2. Key Implementation Details**



- **Vectorized subtraction (**`arr_x - arr_y`**):** Computes all coordinate differences in compiled NumPy code rather than using a Python `for` loop, meeting vectorized computation requirements.
- **Explicit **`dtype=float`**:** Ensures floating-point arithmetic is used consistently even when inputs are integers, and aligns cleanly with returning a Python `float`.
- **Using **`np.linalg.norm(diff_vec, ord=1)`**:** Computes the $L_1$ norm directly; an equivalent vectorized expression is `float(np.sum(np.abs(arr_x - arr_y)))`.
- **Type Casting (**`float(...)`**):** Converts NumPy's scalar output into a standard Python `float`.



---
#### **3. Manhattan vs. Euclidean Distance**



- **Manhattan (**$L_1$**):** Sums $\vert{}x_i - y_i\vert{}$; moves strictly along axis-aligned steps; often more robust than Euclidean distance in high-dimensional spaces or when features have distinct axis-aligned interpretations.



- **Euclidean (**$L_2$**):** Computes $\sqrt{\sum (x_i - y_i)^2}$; measures straight-line ("as the crow flies") distance and penalizes large single-coordinate differences more heavily due to squaring.



---
#### **4. Complexity Analysis**



- **Time Complexity:** $O(N)$, where $N$ is the vector length (linear pass over the elements).
- **Space Complexity:** $O(N)$ to hold the NumPy arrays and the difference vector.