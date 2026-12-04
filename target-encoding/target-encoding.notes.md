### Study Notes: Target Encoding



**1. Core Concept &amp; Formula**



Target encoding (also called **mean encoding**) converts categorical features into numeric features by replacing each category $c$ with the average of the target variable $y$ across all training instances belonging to $c$:

$$\text{encoding}(c) = \frac{1}{\vert{}S_c\vert{}} \sum_{i \in S_c} y_i$$

where $S_c = \{i : \text{cat}_i = c\}$ is the set of indices with category $c$, and $\vert{}S_c\vert{}$ is its frequency count.



---

**2. Key Improvements in Your Updated Code**



- **Pythonic Iteration (**`zip`**):** Replacing `range(len(categories))` with `zip(categories, targets)` eliminates manual index lookups (`categories[i]`, `targets[i]`), making the loop cleaner and less error-prone.



- **Concise Accumulation (**`.get(cat, 0)`**):** Using `dict.get(key, default)` removes the `if/else` branching while maintaining $O(1)$ average-case dictionary lookups.



- **Float Output Guarantee:** Standard division (`/`) in Python 3 always returns a `float` (e.g., `2.0`), matching the requirement for floating-point encodings even when inputs are integers.



- **Complexity:** Runs in $O(N)$** time** (two linear passes over $N$ items) and $O(K + N)$** space** ($K$ unique categories in `sums`/`count` + $N$ elements in the output list).



---

**3. Real-World ML Pitfalls &amp; Best Practices**



- **Target Leakage (Overfitting):** Computing target means across the entire dataset leaks ground-truth target labels into your features—especially for rare categories (a category appearing once gets encoded with its exact target value, causing models to memorize it).

- _Fix:_ Always fit category statistics **strictly on the training set** (or using out-of-fold cross-validation) before transforming validation/test splits.



- **Smoothing (Bayesian / **$m$**-Estimate):** To prevent noisy estimates on low-frequency categories, production encoders blend category mean ($\bar{y}_c$) with the **global target mean** ($\bar{y}$):

$$\text{Smoothed}(c) = \frac{n_c \cdot \bar{y}_c + m \cdot \bar{y}}{n_c + m}$$

where $n_c$ is the category count and $m$ controls how strongly rare categories shrink toward the global mean.



- **Handling Unseen Categories:** At inference time, any new category not present in `sums` should fall back to the **global target mean** ($\bar{y}$) rather than raising a `KeyError`.