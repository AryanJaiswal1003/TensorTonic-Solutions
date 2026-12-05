## **Bernoulli PMF, Mean & Variance**

#### **1. Core Concept**

- **One binary trial:** A Bernoulli variable $X$ equals $1$ with probability $p$ and $0$ with probability $1-p$. The **probability mass function (PMF)** gives the probability of each exact outcome.
- **Moments:** $E[X]=p$ and $mathrm{Var}(X)=p(1-p)$. The mean is the long-run fraction of successes, not the result of any one trial.

---
#### **2. Why Use Bernoulli?**

- **Binary events:** Model one click/no-click, churn/no-churn, or defect/no-defect observation. The number of successes across $n$ independent trials with the same $p$ is **Binomial**, not Bernoulli unless $n=1$.
- **Uncertainty:** Variance is largest at $p=0.5$ and zero at $p=0$ or $p=1$, when the result is certain.

---
#### **3. Key Implementation Details**

- **Keep the input order:** For each value in `x`, the list comprehension assigns `1 - p` to a zero and `p` to a one. `np.array(pmf)` stores these as an array; mean and variance are returned separately as floats.
- **Input assumptions:** Use only `0` and `1` and a probability in $[0,1]$. The current code does not validate these and treats any nonzero outcome as a success. Repeated outcomes lead to repeated entries, so the returned array does not necessarily sum to one.

---
#### **4. Quick Check**

- **Example:** With `x = [0, 1, 1]` and `p = 0.25`, the PMF entries are `[0.75, 0.25, 0.25]`, the mean is `0.25`, and the variance is `0.1875`.
