import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    
    Parameters:
    - X: Input list or array-like data.
    - axis: Axis along which the mean and standard deviation are computed (0 = column-wise).
    - eps: Small threshold to prevent division by zero for constant features.
    """
    # Convert input list to a float NumPy array to ensure accurate floating-point division
    arr = np.array(X, dtype=float)
    
    # Subtract the mean along the specified axis.
    # keepdims=True preserves dimensions (e.g., (1, N) instead of (N,)) so NumPy broadcasting works cleanly.
    centered = arr - np.mean(arr, axis=axis, keepdims=True)
    
    # Compute the population standard deviation (ddof=0 is NumPy's default)
    std_dev = np.std(arr, axis=axis, keepdims=True)

    # Guard against zero or near-zero variance (constant values):
    # If std_dev <= eps, replace it with 1.0 so `0.0 / 1.0` cleanly evaluates to `0.0` instead of `NaN`.
    std_dev = np.where(std_dev > eps, std_dev, 1.0)
    
    # Scale centered values by the standard deviation
    z_score = centered / std_dev

    return z_score