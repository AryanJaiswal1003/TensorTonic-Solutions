## **Vector Norms**



A **vector norm** is a function that measures the "size," "length," or "magnitude" of a vector $\mathbf{v} = [v_1, v_2, \dots, v_n]$.


#### **1. The Three Common Norms**

- $L_1$** Norm (Manhattan Norm)**

- **Formula:** $\Vert{}\mathbf{v}\Vert{}_1 = \sum_{i=1}^{n} \vert{}v_i\vert{}$
- **Intuition:** Measures the total grid distance traveled along the axes, similar to walking city blocks.
- **NumPy:** `np.linalg.norm(v, ord=1)` or `np.sum(np.abs(v))`



- $L_2$** Norm (Euclidean Norm)**

- **Formula:** $\Vert{}\mathbf{v}\Vert{}_2 = \sqrt{\sum_{i=1}^{n} v_i^2}$
- **Intuition:** Measures the straight-line ("as the crow flies") distance from the origin to the point.
- **NumPy:** `np.linalg.norm(v, ord=2)` or `np.sqrt(np.sum(v**2))`



- $L_\infty$** Norm (Infinity / Max Norm)**

- **Formula:** $\Vert{}\mathbf{v}\Vert{}_\infty = \max_{1 \le i \le n} \vert{}v_i\vert{}$
- **Intuition:** Captures only the single largest coordinate magnitude in the vector.
- **NumPy:** `np.linalg.norm(v, ord=np.inf)` or `np.max(np.abs(v))`



---
#### **2. Key Takeaways &amp; ML Applications**

- **Default Behavior in NumPy:** Calling `np.linalg.norm(v)` without specifying `ord` automatically computes the $L_2$** norm**.
- **Sparsity vs. Smoothness in Regularization:**

- $L_1$** regularization (Lasso):** Penalizes the sum of absolute weights, encouraging exact zeros and performing automatic feature selection.
- $L_2$** regularization (Ridge):** Penalizes the sum of squared weights, shrinking large weights smoothly without forcing them to zero.
- **Return Type Gotcha:** Calling `np.linalg.norm()` on a 1D array returns a scalar `np.float64`. If you collect multiple norms in a Python list, wrap the final result in `np.array(result, dtype=np.float64)` so it returns a proper NumPy array rather than a Python list.