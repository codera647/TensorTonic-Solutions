import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    matrixA = np.asarray(A, dtype=float)

    sum = 0
    for i in range(matrixA.shape[0]):
        sum += matrixA[i][i]

    return float(sum)
        
        
        