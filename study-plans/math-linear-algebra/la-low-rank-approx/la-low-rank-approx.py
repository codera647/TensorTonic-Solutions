import numpy as np

def low_rank_approximation(A: list, r: int) -> np.ndarray:
    """
    Returns the best rank-r float64 approximation.
    """
    matrix = np.asarray(A, dtype = np.float64)
    U, s, vT = np.linalg.svd(matrix, full_matrices=False)
    approximation = np.zeros(matrix.shape, dtype = np.float64)

    for index in range(r):
        approximation += s[index] * np.outer(U[:, index], vT[index, :])
    return approximation