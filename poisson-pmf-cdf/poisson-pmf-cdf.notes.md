## **Poisson PMF & CDF**

#### **1. Core Concept**

- **Counts in a fixed interval:** For a Poisson variable with average count $lambda$, the probability of **exactly** $k$ events is $P(X=k)=e^{-lambda}lambda^k/k!$.
- **At most vs. exactly:** The CDF at $k$ is $P(Xle k)=sum_{i=0}^{k} P(X=i)$. As $k$ increases, the CDF cannot decrease.

---
#### **2. Why Use Poisson?**

- **Count data:** A useful baseline for arrivals or alerts over a fixed window when events occur independently at a roughly constant rate. Use a rate for the same interval as the count (e.g., per hour vs. per minute).
- **Model check:** A Poisson distribution has mean and variance both equal to $lambda$. Consider alternatives if the data is substantially more variable than this assumption predicts.

---
#### **3. Key Implementation Details**

- **Reusable calculation:** `math.exp(-lam)`, `math.pow(lam, k)`, and `math.factorial(k)` form the PMF. The CDF sums the same expression from `0` through `k` inclusively.
- **Current input limits:** The branch expects positive `lam` and an integer `k` from `0` through `50`. The result variables are not assigned when that branch is skipped. Mathematically, $lambda=0$ is a valid degenerate case with all mass at zero, but this implementation does not handle it.
- **Tail probability:** `1 - cdf` means **strictly more than** $k$. For very extreme tails, prefer a dedicated survival-function implementation to avoid rounding loss.

---
#### **4. Quick Check**

- **Example:** With `lam = 2` and `k = 1`, the PMF is $2e^{-2}approx0.2707$. The CDF adds $P(X=0)=e^{-2}$, giving $3e^{-2}approx0.4060$.
