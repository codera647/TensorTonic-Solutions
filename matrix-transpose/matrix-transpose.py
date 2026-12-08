import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    matrixA = np.array(A)
    rows, cols = matrixA.shape
    return np.fromfunction(lambda c, r: matrixA[r, c], (cols, rows), dtype=int)
