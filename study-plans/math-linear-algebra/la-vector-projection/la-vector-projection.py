import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    """
    Computes the orthogonal vector projection of vector u onto direction vector v.
    Returns the float64 projection vector.
    """
    # Convert input lists to 64-bit float NumPy arrays for numerical precision
    project_vec = np.array(u, dtype=np.float64)
    dir_vec = np.array(v, dtype=np.float64)

    # Scalar ratio (u · v) / (v · v) scales dir_vec to the shadow length along v;
    # note that v · v equals ||v||^2, avoiding a redundant square root
    vec_projection = (np.dot(project_vec, dir_vec) / np.dot(dir_vec, dir_vec)) * dir_vec

    # Ensure the final output is explicitly cast to np.float64
    return np.asarray(vec_projection, dtype=np.float64)