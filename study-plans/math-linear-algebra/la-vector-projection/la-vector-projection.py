import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 projection of u onto v.
    """

    vector_u = np.asarray(u, dtype=np.float64)
    vector_v = np.asarray(v, dtype=np.float64)

    return (np.dot(vector_u,vector_v) / np.dot(vector_v,vector_v)) * vector_v
    