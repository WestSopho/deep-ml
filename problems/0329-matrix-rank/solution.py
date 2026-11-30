import numpy as np

def matrix_rank(A: np.ndarray, tol: float = 1e-10) -> int:
    """
    Compute the rank of a matrix.
    
    Args:
        A: Input matrix of shape (m, n)
        tol: Tolerance for considering values as zero
    
    Returns:
        The rank of the matrix (integer)
    """
    # Return the rank of the matrix as Python integer
    # Edge cases: zero matrix; pivot as 0; vector with (n,)
    A = A.astype(float)
    n_rows, n_cols = A.shape
    pivot_row = 0
    for col in range(n_cols):
        found = pivot_row + np.nonzero(np.abs(A[pivot_row:,col]) > tol)[0]
        if len(found) == 0:
            continue
        A[[found[0], pivot_row]] = A[[pivot_row,found[0]]]
        for row in range(pivot_row + 1, n_rows):
            A[row,:] -= (A[row,col] / A[pivot_row,col]) *A[pivot_row,:]
        pivot_row += 1
    return pivot_row