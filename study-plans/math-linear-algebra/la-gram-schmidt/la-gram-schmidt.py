import numpy as np


def gram_schmidt(vectors: list) -> np.ndarray:
    """
    Computes an ordered orthonormal basis for the subspace spanned by the input vectors
    using the Classical Gram-Schmidt process.
    
    Args:
        vectors: A list (or 2D array-like) of linearly independent row vectors.
        
    Returns:
        np.ndarray: A float64 array where each row is a unit-length orthogonal vector.
    """
    # Convert input list to a 2D float64 NumPy array for numerical precision
    arr = np.array(vectors, dtype=np.float64)

    # Number of vectors (rows) to orthogonalize
    k_rows = arr.shape[0]

    # Pre-allocate the output matrix Q with the same shape as the input
    Q = np.zeros_like(arr)

    # Iterate through each input vector v_k
    for k in range(k_rows):
        # Start with the original k-th vector (Note: u is a view of arr[k], modifying arr in-place)
        u = arr[k]

        # Subtract the projection of v_k onto each previously computed orthonormal basis vector Q[j]
        for j in range(k):
            # Since Q[j] is already a unit vector (||Q[j]|| = 1), the projection simplifies to (Q[j] · v_k) * Q[j]
            u -= np.dot(Q[j], arr[k]) * Q[j]

        # Normalize the resulting orthogonal vector u_k to unit length to get e_k
        Q[k] = u / np.linalg.norm(u)

    return Q