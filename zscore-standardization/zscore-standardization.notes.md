**1. Core Concept &amp; Formula**



Z-score standardization rescales features so they have a **mean (**$\mu$**) of 0** and a **standard deviation (**$\sigma$**) of 1**:

$$z = \frac{x - \mu}{\sigma}$$

- **Population vs. Sample:** `np.std()` defaults to `ddof=0` (dividing by $N$), which computes the **population** standard deviation as required by the docstring. (For sample standard deviation, you would pass `ddof=1`).



---

**2. Key Implementation Details**

- **Why **`keepdims=True`** matters:** If `arr` has shape `(3, 2)` and you compute `np.mean(arr, axis=0)` without `keepdims=True`, the result has shape `(2,)`. While NumPy can broadcast `(3, 2) - (2,)`, doing the same along `axis=1` produces shape `(3,)`, which fails to broadcast against `(3, 2)`. Setting `keepdims=True` produces `(1, 2)` or `(3, 1)`, guaranteeing safe broadcasting across any axis.

- **Handling Zero Variance (**`eps`**):** When all values along an axis are identical, `centered` is `0` and `std_dev` is `0`. Dividing `0 / 0` produces `NaN`. Using `np.where(std_dev &gt; eps, std_dev, 1.0)` turns the operation into `0.0 / 1.0 = 0.0`, safely keeping constant features centered at zero.



---

**3. ML Best Practice (Train/Test Splits)**

When applying this in a machine learning pipeline, always fit $\mu$ and $\sigma$ **only on the training set**, then reuse those exact values to transform the validation and test sets to avoid data leakage.