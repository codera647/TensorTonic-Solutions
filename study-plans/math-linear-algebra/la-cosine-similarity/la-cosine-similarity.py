import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a float.
    """
    
    dot = np.dot(np.asarray(a,dtype=float),  np.asarray(b,dtype=float))
    norm_a, norm_b = np.linalg.norm(a) , np.linalg.norm(b)
    if norm_a==0 or norm_b==0:
        return 0
    return dot / (norm_a * norm_b)