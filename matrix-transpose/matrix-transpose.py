import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    matrixA = np.array(A)
    matrixB = np.zeros(matrixA.shape[::-1], dtype=matrixA.dtype)

    for (m,n), value in np.ndenumerate(matrixA):
        matrixB[n,m] = value

    return matrixB
