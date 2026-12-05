import numpy as np

def one_hot(y: list, num_classes: int = None) -> np.ndarray:
    """
    Converts a list of integer class labels into a one-hot encoded 2D NumPy array.
    
    Args:
        y: List or 1D sequence of non-negative integer class labels (length N).
        num_classes: Total number of classes (K). If None, inferred as max(y) + 1.
        
    Returns:
        A NumPy array of shape (N, K) with float64 values (0.0 and 1.0).
    """
    # Convert input list to a 1D integer NumPy array for safe indexing and shape inspection
    arr = np.array(y, dtype=int)
    
    # N is the total number of samples (rows in the output matrix)
    N = arr.shape[0]
    
    # Determine the number of columns (K); infer from the highest label if not provided
    K = num_classes if num_classes is not None else int(arr.max()) + 1
    
    # Initialize an (N, K) matrix filled with zeros (default dtype is float64)
    zeros = np.zeros((N, K))

    # Iterate over each row in the matrix alongside its corresponding target class index
    for row, index in zip(zeros, arr):
        # Set the position corresponding to the class label to 1
        row[index] = 1
    
    return zeros