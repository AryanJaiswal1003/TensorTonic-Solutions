import numpy as np


def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Compute the inverse of a square matrix using Gauss-Jordan elimination
    with partial pivoting.

    Args:
        A: Non-empty square numeric matrix (typically passed as a nested list).

    Returns:
        A floating-point NumPy array representing A^{-1}, or None if A is
        singular (no nonzero pivot within tolerance).
    """
    # Cast input to a floating-point NumPy array so divisions produce floats
    matrix = np.array(A, dtype=float)

    # Number of rows/columns in the square matrix (n x n)
    size = matrix.shape[0]

    # Form the augmented matrix [A | I] of shape (size, 2 * size)
    augmented = np.concatenate((matrix, np.eye(size)), axis=1)

    for column in range(size):
        # Partial pivoting: find the row at or below `column` with the largest
        # absolute value in `column` to improve numerical stability
        pivot = column + np.argmax(np.abs(augmented[column:, column]))

        # Treat near-zero pivots as singular (matrix is non-invertible)
        if abs(augmented[pivot, column]) < 1e-12:
            return None

        # Swap the current row with the chosen pivot row across the full augmented width
        augmented[[column, pivot]] = augmented[[pivot, column]]

        # Normalize the pivot row so the leading pivot entry becomes 1.0
        augmented[column] /= augmented[column, column]

        # Eliminate all other entries in `column` (above and below the pivot)
        # to reduce the left block toward the identity matrix I
        for row in range(size):
            if row != column:
                augmented[row] -= augmented[row, column] * augmented[column]

    # Once the left block becomes I, the right block holds A^{-1}
    return augmented[:, size:]