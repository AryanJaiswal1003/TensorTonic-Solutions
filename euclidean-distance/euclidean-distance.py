import numpy as np

def euclidean_distance(x: list, y: list) -> float:
  """
    Computes the Euclidean distance (L2 norm) between two equal-length vectors.
    
    Args:
        x: First input vector as a list of numbers.
        y: Second input vector as a list of numbers.
        
    Returns:
        The Euclidean distance as a standard Python float.
    """
  # Convert input lists to NumPy float arrays to enable vectorized operations
  # and avoid integer truncation or overflow issues.
  arr_x = np.array(x, dtype=float)
  arr_y = np.array(y, dtype=float)

  # Compute element-wise differences (x_i - y_i) without a Python loop.
  vec_diff = arr_x - arr_y

  # Calculate the L2 norm (sqrt(sum((x_i - y_i)^2))) and cast from np.float64 to Python float.
  euclidean_dist = float(np.linalg.norm(vec_diff))

  return euclidean_dist