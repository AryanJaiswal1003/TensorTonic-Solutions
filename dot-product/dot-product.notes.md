## **Dot Product**

#### **1. Core Concept**

- **Multiply, then sum:** For two vectors with the same length, $xcdot y=sum_i x_i y_i$. Multiply matching coordinates, then add the products to get one scalar.
- **Geometric view:** $xcdot y=lVert x
Vert_2lVert y
Vert_2cos(	heta)$. For nonzero vectors, zero dot product means perpendicular directions.

---
#### **2. Why Use a Dot Product?**

- **Weighted sum:** A linear model's score is $wcdot x+b$: each feature is multiplied by its weight, then the products and bias are added.
- **Similarity and projection:** A dot product against a unit direction gives a signed projection length. Unnormalized dot products also depend on magnitude, unlike cosine similarity.

---
#### **3. Key Implementation Details**

- **NumPy:** The current solution calls `np.dot(x, y)`. On two 1D inputs it returns a NumPy scalar; it does not explicitly cast to a Python `float`.
- **Match shapes:** For this exercise, use equally long 1D vectors. `x * y` multiplies coordinate-by-coordinate for arrays but does not sum; 2D inputs to `np.dot` instead use matrix multiplication.
- **Without a helper:** Conceptually, loop over corresponding coordinates and accumulate their products. If implementing it with `zip`, check lengths first because `zip` silently truncates.

---
#### **4. Quick Check**

- **Example:** `[1, 2, -1]` dotted with `[3, -2, 4]` is $3-4-4=-5$. Dotted with itself, the first vector gives $6$, its squared $L_2$ norm.
