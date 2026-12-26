import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    A = np.asarray(matrix, dtype = float)
    return np.real(np.sort(np.linalg.eigvals(A)))