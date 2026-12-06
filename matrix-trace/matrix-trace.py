import numpy as np


def matrix_trace(A: list) -> float:
  """
    Computes the trace (sum of main diagonal elements) of a square matrix.

    Args:
        A: 2D Python list representing an n x n square matrix.

    Returns:
        The trace of the matrix as a standard Python float.
    """
  # Convert the input 2D list into a NumPy float array for indexing
  arr = np.array(A, dtype=float)

  # Get the column count (for a square n x n matrix, this equals n)
  shape = arr.shape[1]

  # Initialize accumulator for the diagonal sum
  trace = 0

  # Sum the main diagonal entries arr[0, 0], arr[1, 1], ..., arr[n-1, n-1]
  for i in range(shape):
    trace += arr[i, i]

  # Return the total as a standard Python float
  return float(trace)