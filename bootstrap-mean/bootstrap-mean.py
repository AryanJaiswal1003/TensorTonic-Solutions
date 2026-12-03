import numpy as np


def bootstrap_mean(
    x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0
) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Convert input list to a 1D NumPy array for fast vectorized indexing and math
    x = np.array(x)

    # Initialize a reproducible random number generator with the given seed
    rng = np.random.default_rng(seed)

    # Sample indices with replacement: shape (n_bootstrap, N) where N = x.size
    index_matrix = rng.integers(0, x.size, size=(n_bootstrap, x.size))

    # Map indices to values (shape: n_bootstrap x N) and compute each resample's mean
    boot_mean = np.mean(x[index_matrix], axis=1)

    # Sort bootstrap means in ascending order (helpful for inspection; quantile works either way)
    boot_mean = np.sort(boot_mean)

    # Total tail probability outside the confidence interval (e.g., 0.05 for 95% CI)
    alpha = 1 - ci

    # Extract lower (alpha/2) and upper (1 - alpha/2) percentile bounds
    lower, upper = np.quantile(boot_mean, [(alpha / 2), (1 - alpha / 2)])

    # Package results as a dictionary (note: NumPy scalars are returned here)
    output = {
        "bootstrap_mean": np.mean(boot_mean),
        "lower": lower,
        "upper": upper,
    }
    return output