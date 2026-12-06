import numpy as np


def manhattan_distance(x: list, y: list) -> float:
  """
    Computes the Manhattan distance (L1 distance) between two equal-length vectors.
    
    Args:
        x: First input vector as a list of numbers.
        y: Second input vector as a list of numbers.
        
    Returns:
        The Manhattan distance as a standard Python float.
    """
  # Convert input lists to NumPy float arrays for vectorized arithmetic
  # and consistent floating-point precision.
  arr_x = np.array(x, dtype=float)
  arr_y = np.array(y, dtype=float)

  # Compute element-wise differences (x_i - y_i) without a Python loop.
  diff_vec = arr_x - arr_y

  # Calculate the L1 norm (sum of absolute coordinate differences) and cast to Python float.
  manhattan_dist = float(np.linalg.norm(diff_vec, ord=1))

  return manhattan_dist