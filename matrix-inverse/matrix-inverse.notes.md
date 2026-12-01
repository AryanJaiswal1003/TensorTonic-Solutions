`Matrix Inverse` function transforms $[A \mid I]$ into $[I \mid A^{-1}]$ using **Gauss-Jordan Elimination with Partial pivoting**.



Any row operation applied simultaneously to $A$ and the identity matrix $I$ represents multiplying both sides by an elementary matrix $E$. Once the left side becomes $I$, those accumulated operations on the right side equal $A^{-1}$.



---
### Step-by-Step Workflow

- **Setup &amp; Augment (**`[A | I]`**):**

- Convert `A` to a `float` NumPy array so divisions don't truncate integers.
- Glue an $n \times n$ identity matrix (`np.eye(size)`) to the right of `A`, creating a matrix of shape `(n, 2n)`.



- **Loop Over Each Column (**`column = 0 ... n - 1`**):** We process one pivot column at a time to turn the left half into the identity matrix.

- **Step A — Partial Pivoting (Stability):** Look at the current column from row `column` downward (`augmented[column:, column]`) and find the row with the largest absolute value (`pivot`). Choosing the largest value prevents division by tiny numbers and reduces floating-point rounding error.
- **Step B — Singularity Check:** If `abs(augmented[pivot, column]) &lt; 1e-12`, the column has no valid non-zero pivot—meaning the matrix is singular (non-invertible)—so return `None`.
- **Step C — Row Swap:** Swap `augmented[column]` and `augmented[pivot]` so the largest value sits cleanly on the diagonal.
- **Step D — Normalize Pivot Row:** Divide the entire pivot row by `augmented[column, column]` so the diagonal entry becomes `1.0`.
- **Step E — Eliminate Above &amp; Below:** For every other row (`row != column`), subtract `augmented[row, column] * augmented[column]`. This zeros out every entry in `column` except the `1.0` on the diagonal.



- **Extract Result:**

- After all columns are processed, the left half is $I$ and the right half (`augmented[:, size:]`) is $A^{-1}$.



---
### Quick Visual Trace (,`A = [[1, 2], [3, 4]]`,)



- **Start:** $\begin{bmatrix} 1 &amp; 2 &amp; \mid &amp; 1 &amp; 0 \\ 3 &amp; 4 &amp; \mid &amp; 0 &amp; 1 \end{bmatrix}$

- **Col 0 (Swap R0 &amp; R1, scale R0 by **$1/3$**, eliminate R1):** $\begin{bmatrix} 1 &amp; 4/3 &amp; \mid &amp; 0 &amp; 1/3 \\ 0 &amp; 2/3 &amp; \mid &amp; 1 &amp; -1/3 \end{bmatrix}$

- **Col 1 (Scale R1 by **$3/2$**, eliminate R0):** $\begin{bmatrix} 1 &amp; 0 &amp; \mid &amp; -2 &amp; 1 \\ 0 &amp; 1 &amp; \mid &amp; 1.5 &amp; -0.5 \end{bmatrix}$

- **Return Right half:** `[[-2.0, 1.0], [1.5, -0.5]]`



---
### Key Takeaways to Remember

- **Time Complexity:** $O(n^3)$ — outer loop runs $n$ times, inner row elimination updates $n$ rows of length $2n$.
- **Space Complexity:** $O(n^2)$ — stores the $n \times 2n$ augmented matrix.
- **Why **`column:`** in **`np.argmax`**?** We only search at or below the diagonal (`column:`) because rows above `column` already have their pivots locked in place; swapping an earlier row would undo previous work.