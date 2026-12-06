import numpy as np


def matrix_multiply(A: list, B: list) -> np.ndarray:
  """
    Computes the matrix product C = A @ B for two compatible 2D lists.

    Args:
        A: 2D list of shape (m, k) representing the left matrix.
        B: 2D list of shape (k, n) representing the right matrix.

    Returns:
        A NumPy float64 array of shape (m, n) containing the matrix product.
    """
  # Convert input list A to a NumPy float64 array with shape (m, k)
  arr_A = np.array(A, dtype=float)

  # Convert input list B to a NumPy float64 array with shape (k, n)
  arr_B = np.array(B, dtype=float)

  # Contract the shared inner dimension k by taking dot products between
  # rows of arr_A and columns of arr_B, returning a float64 array of shape (m, n)
  return np.dot(arr_A, arr_B)