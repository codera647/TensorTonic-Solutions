import numpy as np

def solve_linear_system(A: list, b: list) -> np.ndarray:
    """
    Returns the float64 solution vector.
    """
    matrixA = np.asarray(A, dtype=np.float64)
    vectorb = np.asarray(b, dtype=np.float64)

    return np.linalg.solve(matrixA, vectorb)