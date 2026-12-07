import numpy as np

def svd(A: list) -> dict:
    """
    Computes the economy Singular Value Decomposition (A = U @ diag(s) @ Vt).
    Returns a dictionary containing float64 arrays U, s, and Vt.
    """
    # Convert input list of lists to a 64-bit float NumPy array of shape (m, n)
    arr = np.asarray(A, dtype=np.float64)

    # Compute the economy (compact) SVD by setting full_matrices=False:
    # - U: left singular vectors of shape (m, k), where k = min(m, n)
    # - s: 1D array of singular values of length k, sorted in descending order
    # - Vt: conjugate transpose of right singular vectors of shape (k, n)
    U, s, Vt = np.linalg.svd(arr, full_matrices=False)

    # Package the decomposition components into a dictionary for structured access
    output = {
        "U": U,
        "s": s,
        "Vt": Vt
    }
    return output