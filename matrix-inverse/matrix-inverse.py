import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    matrixA = np.asarray(A, dtype = float)
    size = matrixA.shape[0]
    aug_mat = np.concatenate((matrixA, np.eye(size)), axis=1)
    
    for coloum in range(size):
        pivot = coloum + np.argmax(np.abs(aug_mat[coloum: , coloum]))
        if abs(aug_mat[pivot, coloum]) < 1e-12:
            return None
        aug_mat[[coloum, pivot]] = aug_mat[[pivot, coloum]]
        aug_mat[coloum] /= aug_mat[coloum, coloum]
        for row in range(size):
            if row != coloum:
                aug_mat[row] -= aug_mat[row , coloum] * aug_mat[coloum]

    return aug_mat[:, size: ]