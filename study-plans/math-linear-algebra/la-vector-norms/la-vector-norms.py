import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    vector = np.asarray(v, dtype = float)
    abs_vec = np.abs(vector)
    l1 = np.sum(abs_vec)
    l2 = np.sqrt(np.sum(vector**2))
    l3 = np.max(abs_vec)
    return [l1, l2, l3]