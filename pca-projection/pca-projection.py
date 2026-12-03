import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top k principal components.
    """
    # Convert input list to a float NumPy array of shape (N samples, d features)
    X = np.array(X, dtype=float)
    N = X.shape[0]
    
    # 1. Center the data by subtracting the mean of each feature (column-wise)
    centered = X - X.mean(axis=0)

    # 2. Compute the d x d sample covariance matrix (dividing by N - 1 for Bessel's correction)
    cov = np.dot(centered.T, centered) / (N - 1)
    
    # 3. Compute eigenvalues and eigenvectors (eigh is optimized for symmetric matrices like covariance)
    eigvals, eigvec = np.linalg.eigh(cov)

    # Sort eigenvalues in descending order to find directions of maximum variance
    order = np.argsort(eigvals)[::-1]
    
    # Select the top-k eigenvectors to form the d x k projection matrix W
    W = eigvec[:, order][:, :k]

    # 4. Project the centered data onto the new k-dimensional subspace
    proj = np.dot(centered, W)
    
    # Convert back to a standard Python list of lists to match the type signature
    return proj.tolist()