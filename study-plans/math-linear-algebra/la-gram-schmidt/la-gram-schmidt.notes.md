## **Gram-Schmidt Orthogonalization**


#### **1. Core Concept**



The **Gram-Schmidt process** takes a set of linearly independent vectors $\{v_1, v_2, \dots, v_n\}$ and converts them into an **orthonormal basis** $\{e_1, e_2, \dots, e_n\}$ that spans the exact same subspace:

- **Orthogonal:** Every pair of distinct vectors is perpendicular ($e_i \cdot e_j = 0$ for $i \neq j$).
- **Normal (Unit Length):** Every vector has a Euclidean norm (magnitude) of $1$ ($\Vert{}e_i\Vert{} = 1$).



---
#### **2. How the Algorithm Works**



**For each vector **$v_k$**:**



1. **Remove Parallel Components (Orthogonalization):** Subtract the projections of $v_k$ onto all previously finalized basis vectors $e_1, \dots, e_{k-1}$. What remains ($u_k$) is strictly perpendicular to the subspace already built:

$$u_k = v_k - \sum_{j=1}^{k-1} (v_k \cdot e_j) e_j$$

_(Note: Because _$e_j$_ is already normalized, we skip dividing by _$e_j \cdot e_j$_ since it equals _$1$_.)_



1. **Scale to Unit Length (Normalization):** Divide $u_k$ by its length:

$$e_k = \frac{u_k}{\Vert{}u_k\Vert{}}$$


#### **3. Important Implementation Details &amp; Edge Cases**



- **In-Place Mutation Subtlety:** In your snippet, `u = arr[k]` creates a NumPy **view**, not a copy. Because `u -= ...` modifies `arr[k]` in-place, `np.dot(Q[j], arr[k])` inside the inner loop actually uses the _partially updated_ vector $u_k^{(j)}$ rather than the original $v_k$. That means your code unintentionally implements **Modified Gram-Schmidt (MGS)**—which is actually _more_ numerically stable in floating-point arithmetic than Classical Gram-Schmidt! To make this explicit and readable, use `u = arr[k].copy()` and `np.dot(Q[j], u)`.



- **Linear Dependence:** If the input vectors are linearly dependent, one of the $u_k$ vectors will become all zeros (`norm(u) == 0`), causing a division-by-zero warning/`NaN` values. In production code, check `if np.linalg.norm(u) &lt; 1e-12:` before dividing.



- **Connection to QR Decomposition:** Stacking these orthonormal vectors as columns forms matrix $Q$ in $A = QR$, where $R$ stores the dot-product projection coefficients above the diagonal and the pre-normalized norms $\Vert{}u_k\Vert{}$ on the diagonal.