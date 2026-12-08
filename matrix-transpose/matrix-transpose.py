import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    matrixA = np.array(A)
    rows, cols = matrixA.shape
    matrixB = np.empty((cols, rows), dtype=matrixA.dtype)
    
    flat = matrixA.ravel()
    for c in range(cols):
        matrixB[c] = flat[c::cols]
        
    return matrixB
