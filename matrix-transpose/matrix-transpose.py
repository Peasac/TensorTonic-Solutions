import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    x = np.array(A)
    n,m = x.shape
    y=np.zeros((m,n))
    for i in range(n):
        for j in range(m):
            y[j][i] = x[i][j]
    return y
    # Write code here
    pass
