# Import dependencies
import numpy as np

def normalize_vector(vector):
    """
    Normalize a vector to unit length (1) to perform inner product similarity.
    """
    np_vector = np.array(vector)
    norm = np.linalg.norm(vector)

    if norm == 0:
        raise ValueError("Cannot normalize a zero vector")
    
    return np_vector / norm
