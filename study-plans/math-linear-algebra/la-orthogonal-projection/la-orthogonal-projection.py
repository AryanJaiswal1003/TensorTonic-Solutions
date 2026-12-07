import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    """
    Computes the orthogonal projection matrix P onto the column space of A.
    Returns the float64 projector of shape (m, m).
    """
    # Convert input list of lists to a 64-bit float NumPy array of shape (m, n)
    mat_A = np.array(A, dtype=np.float64)

    # Compute the Gram matrix G = A^T A of shape (n, n), which is symmetric
    # and positive definite since A has full column rank
    G = np.dot(mat_A.T, mat_A)

    # Solve (A^T A) X = A^T for X = (A^T A)^(-1) A^T directly via linear system
    # solver rather than computing an explicit matrix inverse
    X = np.linalg.solve(G, mat_A.T)

    # Left-multiply by A to form P = A (A^T A)^(-1) A^T of shape (m, m)
    return mat_A @ X