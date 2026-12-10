import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """
    matrixA = np.asarray(A, dtype=np.float64)
    matrixB = np.asarray(B, dtype=np.float64)

    return matrixA @ matrixB