import numpy as np

def eigendecompose(A: list) -> dict:
    """
    Returns sorted float64 eigenvalues and eigenvectors in a dictionary.
    """
    matrix = np.asarray(A, dtype = np.float64)
    eigenvalues, eigenvectors = np.linalg.eig(matrix)

    seq = np.argsort(-eigenvalues)

    return {
        "eigenvalues": eigenvalues[seq],
        "eigenvectors": eigenvectors[seq]
    }
    