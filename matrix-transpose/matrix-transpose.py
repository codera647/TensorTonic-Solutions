import numpy as np


def matrix_transpose(A: list) -> np.ndarray:
    matrixA = np.array(A)
    rows, cols = matrixA.shape
    matrixB = np.empty((cols, rows), dtype=matrixA.dtype)
    
    for r in range(rows):
        for c in range(cols):
            matrixB[c, r] = matrixA[r, c]
            
    return matrixB
