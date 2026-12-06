import numpy as np


def matrix_vector_multiply(A: list, x: list) -> np.ndarray:
  """
    Computes the matrix-vector product y = A @ x for a 2D list/matrix A
    and a 1D list/vector x.

    Args:
        A: Rectangular 2D list of shape (m, n) representing the matrix.
        x: 1D list of length n representing the input vector.

    Returns:
        A 1D NumPy float64 array of shape (m,) containing the result vector.
    """
  # Convert the input 2D list A into a NumPy float64 array (shape: m x n)
  arr_A = np.array(A, dtype=float)

  # Convert the input 1D list x into a NumPy float64 array (shape: n,)
  arr_x = np.array(x, dtype=float)

  # Compute the dot product across the last axis of arr_A (columns) and arr_x,
  # returning a 1D float64 array of shape (m,)
  return np.dot(arr_A, arr_x)