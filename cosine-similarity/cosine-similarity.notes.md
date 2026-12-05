## **Cosine Similarity**

#### **1. Core Concept**

- **Measures direction:** For nonzero real vectors, $cos(	heta)=rac{acdot b}{lVert a
Vert_2lVert b
Vert_2}$. A result of $1$ means the same direction, $0$ means perpendicular, and $-1$ means opposite.
- **Magnitude is normalized away:** Multiplying either vector by a positive scalar does not change the score.

---
#### **2. Why Use Cosine Similarity?**

- **Embeddings:** Rank documents, queries, or items when orientation matters more than vector length. Use Euclidean distance instead if differences in size should affect the score.
- **Connection to dot product:** For vectors already normalized to unit length, cosine similarity is just their dot product.

---
#### **3. Key Implementation Details**

- **NumPy steps:** `np.dot(a, b)` computes the numerator; two `np.linalg.norm` calls supply the denominator. Use vectors of equal length.
- **Zero-vector gotcha:** The mathematical score is undefined when either norm is zero. This solution intends to return `0.0` in that case, but currently divides before checking the denominator. That can emit a warning or raise if NumPy is configured to treat invalid operations as errors. Check the denominator before dividing in a robust implementation.

---
#### **4. Quick Check**

- **Example:** `[2, 0]` and `[10, 0]` give `1.0`; `[2, 0]` and `[0, 5]` give `0.0`. In the second pair, both norms are positive: the zero comes from the angle, not a missing direction.
