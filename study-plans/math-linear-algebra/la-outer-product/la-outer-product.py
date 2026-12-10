import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """
    vectorA = np.asarray(u, dtype=float)
    vectorB = np.asarray(v, dtype=float)

    return np.outer(vectorA, vectorB)