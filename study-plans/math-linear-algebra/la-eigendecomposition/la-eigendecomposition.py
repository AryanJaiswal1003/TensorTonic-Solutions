import numpy as np


def eigendecompose(A: list) -> dict:
    """
    Compute sorted float64 eigenvalues and unit-length eigenvectors of square matrix A.

    Eigenpairs are ordered by descending eigenvalue magnitude (|eigenvalue|).
    """
    # Convert input nested list to a NumPy float64 array without copying if already float64
    arr = np.asarray(A, dtype=np.float64)

    # Compute eigenvalues (shape: (n,)) and column-wise eigenvectors (shape: (n, n))
    # so that arr @ eigenvectors[:, i] == eigenvalues[i] * eigenvectors[:, i]
    eigenvalues, eigenvectors = np.linalg.eig(arr)

    # Get index order for sorting by descending magnitude (largest |lambda| first)
    idx = np.argsort(np.abs(eigenvalues))[::-1]

    # Normalize each eigenvector column independently to Euclidean (L2) norm = 1
    eigenvectors /= np.linalg.norm(eigenvectors, axis=0)

    # Reorder both eigenvalues and eigenvector columns using the same index permutation
    return {
        "eigenvalues": eigenvalues[idx],
        "eigenvectors": eigenvectors[:, idx],
    }