import numpy as np

def svd(A: list) -> dict:
    """
    Returns a dictionary containing float64 arrays U, s, and Vt.
    """
    matrix_A = np.asarray(A, dtype = np.float64)
    u, s, vt = np.linalg.svd(matrix_A, full_matrices = False)
    return {
        "U" : u,
        "s" : s,
        "Vt" : vt
    }