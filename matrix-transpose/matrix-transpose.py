import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    row = len(A)
    col = len(A[0])
    transpose_matrix = np.zeros((col, row), dtype=type(A[0][0]))
    for i in range(row):
        for j in range(col): 
            transpose_matrix[j][i] = A[i][j]
            
    return transpose_matrix
    pass
