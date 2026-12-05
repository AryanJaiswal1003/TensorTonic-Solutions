import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    # Convert the input Python list into a 1D NumPy array of 64-bit floats
    # and initialize an empty list to collect the computed norms
    arr, result = np.array(v, dtype = float), []

    # Iterate over the three norm orders:
    # 1 -> L1 norm (Manhattan)
    # 2 -> L2 norm (Euclidean)
    # np.inf -> Infinity norm (Max)
    for norm in [1, 2, np.inf]:
        # Compute the specified norm using NumPy's linear algebra module
        vec = np.linalg.norm(arr, ord = norm)
        result.append(vec)
    
    return np.array(result, dtype=float)
    