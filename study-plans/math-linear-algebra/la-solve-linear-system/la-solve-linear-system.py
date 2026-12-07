import numpy as np

def solve_linear_system(A: list, b: list) -> np.ndarray:
    """
    Solves the system of linear equations Ax = b for x.
    Returns the float64 solution vector.
    """
    # Convert input lists to NumPy arrays with 64-bit floating-point precision
    # to ensure numerical stability and meet the required output dtype
    arr_A = np.array(A, dtype=np.float64)
    arr_B = np.array(b, dtype=np.float64)

    # Solve Ax = b directly using LU decomposition (via LAPACK)
    # This avoids explicitly computing the inverse of A (A^-1)
    return np.linalg.solve(arr_A, arr_B)