import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Compute the one-sample t-statistic for sample observations `x`
    against a hypothesized population mean `mu0`.

    Formula:
        t = (x_bar - mu0) / (s / sqrt(n))
        where s = sqrt( (1 / (n - 1)) * sum((x_i - x_bar)^2) )

    Args:
        x: One-dimensional list of numeric observations (length >= 2).
        mu0: Hypothesized population mean under the null hypothesis.

    Returns:
        The t-statistic as a Python float.
    """
    # Convert input list to a NumPy array for vectorized numerical operations
    arr = np.array(x)

    # Numerator: difference between the sample mean (x_bar) and hypothesized mean (mu0)
    mean = np.mean(arr) - mu0

    # Sample standard deviation with Bessel's correction (ddof=1 divides by n - 1),
    # divided by sqrt(n) to get the standard error of the mean (SE)
    std_error = np.std(arr, ddof=1) / np.sqrt(arr.size)

    return mean / std_error