## **Expected Value of a Discrete Distribution**

#### **1. Core Concept**

- **Probability-weighted mean:** If outcome $x_i$ occurs with probability $p_i$, then $E[X]=sum_i x_i p_i$. Multiply each outcome by its probability, then add.
- **Long-run meaning:** This is the average over many repetitions, not a promise about the next draw. The result need not be one of the possible outcomes.

---
#### **2. Why Use Expected Value?**

- **Decision-making:** Compare expected costs, rewards, or returns by combining what can happen with how likely each outcome is. In RL, expected reward averages over the possible outcomes.
- **Equal probabilities:** If every outcome is equally likely, the formula reduces to the ordinary arithmetic mean.

---
#### **3. Key Implementation Details**

- **Vectorized calculation:** `np.array(x) * np.array(p)` multiplies matching entries, and `np.sum` adds the products. The solution's `.astype('float')` makes the NumPy result floating-point; use `float(...)` if you specifically need a Python float.
- **Input assumptions:** Use equal-length 1D arrays with nonnegative probabilities summing to one. The solution does not validate this; some mismatched shapes can broadcast instead of raising. If inputs are counts or weights, normalize them first when their total is positive.

---
#### **4. Quick Check**

- **Example:** Outcomes `[0, 10]` with probabilities `[0.8, 0.2]` give $0(0.8)+10(0.2)=2$, even though you can never draw an outcome of `2`.
