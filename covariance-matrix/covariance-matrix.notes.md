## **Sample Covariance Matrix**

#### **1. Core Concept**

- **Joint variation:** Covariance is positive when two features often move together relative to their means, and negative when they tend to move in opposite directions. A value near zero means little linear co-movement, not necessarily independence.
- **Matrix shape:** For $n$ rows of observations and $d$ feature columns, the result is a symmetric $d 	imes d$ matrix. The diagonal contains sample variances.

---
#### **2. Why Use Covariance?**

- **PCA:** The covariance matrix summarizes how centered features spread together. Its eigenvectors give principal directions and its eigenvalues give the variances along them.
- **Scale matters:** Covariance depends on feature units. If you want unitless comparisons, standardize the features or use the correlation matrix.

---
#### **3. Key Implementation Details**

- **Center columns:** `np.mean(X, axis=0)` finds one mean per feature. Broadcasting subtracts that vector from each row to get $X_c$.
- **Multiply in the right order:** `np.dot(centered.T, centered)` computes $X_c^T X_c$ of shape $d 	imes d$. Reversing the order produces an $n 	imes n$ matrix comparing rows.
- **Sample denominator:** Divide by $n-1$, not the number of columns. The input needs at least two observations; the current code does not guard against a zero denominator.

---
#### **4. Quick Check**

- **Example:** `[[1, 2], [2, 4], [3, 6]]` gives `[[1, 2], [2, 4]]`. The second feature is twice the first, so its variance is four times as large.
