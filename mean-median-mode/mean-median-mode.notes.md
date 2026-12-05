## **Mean, Median & Mode**

#### **1. Core Concept**

- **Mean:** Sum the observations and divide by the count. **Median:** Sort the observations and take the center value (or the average of the two center values if the count is even).
- **Mode:** The value with the highest frequency. More than one value can tie for that frequency, so a function returning one value needs a tie rule.

---
#### **2. Why Use Each One?**

- **Mean vs. median:** The mean uses every magnitude, so large outliers can pull it upward. The median is often a better description of a typical house price or salary when the data is skewed.
- **Mode:** Useful for the most frequent category, even when an arithmetic average is meaningless. This particular function expects numeric values and returns floats.

---
#### **3. Key Implementation Details**

- **NumPy and counts:** `np.mean` and `np.median` handle the first two values; `Counter(x)` counts observations for the mode. The return dictionary converts each result to a Python `float`.
- **Tie behavior in this code:** If *all* counts match, it chooses the smallest value. Otherwise, `most_common(1)` breaks a top-frequency tie by first appearance, not by smallest value. If the desired rule is always the smallest tied mode, take the minimum among the values with the maximum count.
- **Empty input:** There is no useful result for an empty list here; the frequency checks require at least one value.

---
#### **4. Quick Check**

- **Example:** `[1, 2, 2, 100]` gives mean `26.25`, median `2.0`, and mode `2.0`. With `[4, 4, 2, 2, 9]`, the current code returns mode `4.0`, even though `2` has the same frequency.
