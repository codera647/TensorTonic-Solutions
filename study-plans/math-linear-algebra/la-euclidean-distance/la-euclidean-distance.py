import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a float.
    """
    return np.sqrt(np.sum((np.asarray(x,dtype=float)-np.asarray(y,dtype=float))**2))