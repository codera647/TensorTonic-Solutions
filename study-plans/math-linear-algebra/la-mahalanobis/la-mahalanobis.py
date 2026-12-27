import numpy as np

def mahalanobis_distance(x: list, mean: list, cov: list) -> float:
    """
    Returns the Mahalanobis distance as a Python float.
    """
    x = np.asarray(x, dtype = float)
    mean = np.asarray(mean, dtype = float)
    cov = np.asarray(cov, dtype = float)
    
    diff = x - mean
    return np.sqrt(diff @ np.linalg.solve(cov, diff))