import numpy as np


def matrix_transpose(A: list) -> np.ndarray:
  """
    Computes the transpose of a 2D matrix without mutating the input or
    using built-in transpose shortcuts (.T or np.transpose).

    Args:
        A: 2D Python list of shape (N, M) representing the input matrix.

    Returns:
        A new NumPy array of shape (M, N) containing the transposed elements.
    """
  # Convert the input 2D list into a NumPy float array without modifying A
  arr = np.array(A, dtype=float)

  # Extract the original dimensions: N rows and M columns
  rows, cols = arr.shape

  # Pre-allocate a new output array with swapped dimensions (M rows, N cols)
  zeros = np.zeros((cols, rows))

  # Iterate over every element (i, j) in the original matrix
  for row in range(rows):
    for col in range(cols):
      # Swap indices so position (row, col) moves to (col, row)
      zeros[col, row] = arr[row, col]

  # Return the newly allocated transposed matrix of shape (M, N)
  return zeros