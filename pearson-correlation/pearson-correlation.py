import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    X = np.asarray(X, dtype=float)
    X_centered = X - np.mean(X, axis=0)
    
    std = np.std(X, axis=0, ddof=1)
    Z = X_centered / std
    
    n = X.shape[0]
    R = (Z.T @ Z) / (n - 1)
    return R
    pass