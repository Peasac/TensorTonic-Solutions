import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a = np.asarray(a,dtype=float)
    b = np.asarray(b,dtype=float)
    maga = np.linalg.norm(a)
    magb = np.linalg.norm(b)
    if (maga == 0 or magb == 0):
        return 0.0
    
    return ((np.dot(a,b)/(maga*magb)))
    
    # Write code here
    pass