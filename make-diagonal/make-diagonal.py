import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    n = len(v)
    A = np.zeros((n,n))

    for i in range(n):
        A[i][i] = v[i]

    return A
    