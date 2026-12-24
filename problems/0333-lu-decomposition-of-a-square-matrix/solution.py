import numpy as np

def lu_decomposition(A: list) -> tuple:
    """
    Perform LU decomposition on a square matrix using Doolittle's method.
    
    Args:
        A: Square matrix as a list of lists
    
    Returns:
        tuple: (L, U) where L is lower triangular with 1s on diagonal,
               U is upper triangular, and A = L @ U
    """
    # Edge cases: A list of lists; A has integer entries.
    A = np.array(A, dtype=float)
    n = A.shape[0]
    L = np.eye(A.shape[0], dtype=float)
    pivot_row = 0
    for col in range(n):
        for row in range(pivot_row + 1, n):
            L[row, col] = A[row, col] / A[pivot_row, col]
            A[row] -= L[row, col] * A[pivot_row]
        pivot_row += 1
    return L, A