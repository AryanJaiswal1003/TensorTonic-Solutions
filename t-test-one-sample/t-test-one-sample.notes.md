## **One-Sample t-Test**

#### **1. Core Concept**

- **Compare one mean to a claim:** The null hypothesis is $H_0:mu=mu_0$. The statistic is $t=rac{ar{x}-mu_0}{s/sqrt{n}}$ with $n-1$ degrees of freedom under the usual t-test assumptions.
- **Read the sign:** A positive statistic means the sample mean is above the proposed mean; negative means below. The magnitude measures how many **standard errors** away it is.

---
#### **2. Why Use a t-Test?**

- **Unknown population spread:** Use the sample standard deviation to estimate uncertainty, for example when comparing average independent response times to a stated benchmark.
- **Know the assumptions:** The usual test assumes independent observations and a normally distributed population for exact small-sample inference. Strong skew or outliers can make small-sample results unreliable.

---
#### **3. Key Implementation Details**

- **Numerator:** `np.mean(arr) - mu0` is the difference from the hypothesized mean. The variable named `mean` in this code holds that difference, not the raw sample mean.
- **Denominator:** `np.std(arr, ddof=1) / np.sqrt(arr.size)` is the standard error. Do not divide by the standard deviation alone. Use at least two observations and nonzero sample spread; the code does not guard against invalid denominators.
- **Statistic only:** The function returns the $t$ statistic, not a p-value or a decision. To compute a p-value, use the t distribution with $n-1$ degrees of freedom and the chosen one- or two-sided alternative.

---
#### **4. Quick Check**

- **Example:** With `x = [2, 4, 6]` and `mu0 = 3`, the sample mean is `4` and sample standard deviation is `2`. So $t=1/(2/sqrt{3})approx0.866$ with $2$ degrees of freedom.
