import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    matix = np.asarray(matrix, dtype = float)

    order_map = {
        "l1": 1,
        "l2": 2,
        "linf": np.inf,
        "inf": np.inf,
        "max": np.inf
    }

    key = norm_type.lower().strip()

    if axis == None:
        norms = np.linalg.norm(matix.ravel(), order_map[key])
        return matrix/ (norms if norms != 0 else 1)

    norms = np.linalg.norm(matix, order_map[key], axis, keepdims=True)
    norms = np.where(norms == 0, 1, norms)
    return matrix/norms

    
    