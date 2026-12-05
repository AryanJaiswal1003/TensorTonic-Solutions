## **Multi-Class One-Hot Encoding**


#### **1. Core Concept**

- **Definition:** Transforms categorical integer labels $y \in \{0, 1, \dots, K-1\}$ into binary vectors of length $K$, where a `1` is placed at index $y$ and `0` everywhere else.
- **Output Shape:** For $N$ samples and $K$ classes, the resulting matrix $Y$ has shape $(N, K)$, where $Y_{ij} = 1$ if $y_i = j$, and $0$ otherwise.



---
#### **2. Why Use One-Hot Encoding?**

- **Removes False Ordering:** Integer labels (`0, 1, 2`) imply an ordinal relationship ($0 &lt; 1 &lt; 2$). One-hot encoding treats all categories as equally distinct (Hamming distance = $2$ between any two different classes).
- **Model Compatibility:** Linear models, logistic regression, and neural networks expect continuous numerical inputs rather than arbitrary category IDs.



---
#### **3. Key Implementation Details**

- **Inferring **$K$** (**`num_classes=None`**):** When `num_classes` is omitted, set $K = \max(y) + 1$ to account for 0-based indexing (e.g., labels `[0, 1, 3]` require $K = 4$ columns).
- **Explicit **`num_classes`**:** Passing a larger `num_classes` adds trailing zero columns—useful when a batch or training split doesn't contain every possible class.
- **Validation Edge Cases:** Labels must be non-negative integers strictly less than $K$ ($0 \le y_i &lt; K$); otherwise, indexing raises an `IndexError` or wraps negatively.
- **Data Type (**`dtype`**):** Defaulting to `float` (`np.zeros` default) ensures compatibility with matrix multiplications and loss functions like Cross-Entropy.



---
#### **4. Reverse Operation &amp; Alternatives**

- **Decoding back to integers:** Use `np.argmax(Y, axis=1)` to recover the original class index (also works on predicted softmax probability distributions).
- **When NOT to use:** For high-cardinality features (e.g., $K = 10,000$), one-hot matrices become too sparse and memory-heavy; prefer **embedding layers**, **feature hashing**, or **target encoding**.