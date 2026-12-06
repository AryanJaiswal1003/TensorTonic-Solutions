import numpy as np


def outer_product(u: list, v: list) -> np.ndarray:
  """
    Computes the outer product M = u @ v^T of two 1D vectors as a float64 matrix.

    Args:
        u: 1D list of numbers of length m (controls the rows of the output).
        v: 1D list of numbers of length n (controls the columns of the output).

    Returns:
        A NumPy float64 array of shape (m, n) where M[i, j] = u[i] * v[j].
    """
  # Convert 1D input list u to a float64 NumPy array of shape (m,)
  arr_u = np.array(u, dtype=np.float64)

  # Convert 1D input list v to a float64 NumPy array of shape (n,)
  arr_v = np.array(v, dtype=np.float64)

  # Compute all pairwise products u_i * v_j, returning a float64 array of shape (m, n)
  return np.outer(arr_u, arr_v)