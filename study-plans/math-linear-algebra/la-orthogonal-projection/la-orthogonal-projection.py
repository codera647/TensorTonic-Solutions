import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    """
    Returns the float64 projector onto the column space of A.
    """
    matrix_A = np.asarray(A, dtype=float)
    gram_mat = matrix_A.T @ matrix_A
    linear_sys = np.linalg.solve(gram_mat, matrix_A.T)
    return A @ linear_sys
    