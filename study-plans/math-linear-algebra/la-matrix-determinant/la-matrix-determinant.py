import numpy as np


def matrix_determinant(A: list) -> float:
  """
    Computes the determinant of a square matrix as a standard Python float.

    Args:
        A: Non-empty 2D Python list of shape (n, n) representing a square matrix.

    Returns:
        The determinant of A as a Python float.
    """
  # Convert input list A to a 2D NumPy float64 array as required by the problem
  arr = np.array(A, dtype=np.float64)

  # Compute the determinant via LU decomposition in NumPy's linear algebra module
  determinant = np.linalg.det(arr)

  # Cast from np.float64 to a built-in Python float
  return float(determinant)