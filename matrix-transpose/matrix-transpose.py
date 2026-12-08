import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    if not A or not A[0]:
        return np.empty((0, 0))
    rows, cols = len(A), len(A[0])
    return np.array([[A[r][c] for r in range(rows)] for c in range(cols)])
