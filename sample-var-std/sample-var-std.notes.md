## **Sample Variance & Standard Deviation**

#### **1. Core Concept**

- **Sample variance:** $s^2=rac{1}{n-1}sum_i(x_i-ar x)^2$. Subtract the sample mean, square each deviation to remove sign, add, then divide by $n-1$.
- **Standard deviation:** $s=sqrt{s^2}$. Variance is measured in squared units, while standard deviation has the original units.

---
#### **2. Why Use Both?**

- **Compare spread:** Two samples can have the same mean but very different variability. Standard deviation makes that spread easier to interpret in the original units.
- **ML and statistics:** Standardization divides centered values by a chosen standard deviation; variance also appears on the diagonal of a covariance matrix. Fit scaling statistics on training data only when evaluating a model.

---
#### **3. Key Implementation Details**

- **NumPy steps:** `np.mean(x)` gets the mean, `centered ** 2` squares the deviations, and `np.sqrt(variance)` produces standard deviation. The final dictionary converts both results to Python floats.
- **Bessel's correction:** Use $n-1$ because the center was estimated from the same sample. For the variance of a complete population, divide by $n$. `np.var(x, ddof=1)` and `np.std(x, ddof=1)` reproduce the sample formulas.
- **Edge cases:** Use at least two values. A constant sample has variance and standard deviation zero; a one-item sample does not have a defined sample variance.

---
#### **4. Quick Check**

- **Example:** For `[2, 4, 6]`, deviations are `[-2, 0, 2]`. The squared deviations sum to `8`; dividing by `2` gives variance `4.0` and standard deviation `2.0`.
