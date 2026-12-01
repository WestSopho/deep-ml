import numpy as np


def rref(matrix):
    A = matrix.astype(float)
    n_rows, n_cols = A.shape
    pivot_row = 0
    tol = 1e-14
    
    for col in range(n_cols):
        found = pivot_row + np.nonzero(np.abs(A[pivot_row:,col]) > tol)[0]
        if len(found) == 0:
            continue
        A[[found[0], pivot_row]] = A[[pivot_row, found[0]]]
        A[pivot_row,:] /= A[pivot_row, col]
        for row in range(n_rows):
            if pivot_row == row:
                continue
            A[row,:] -= (A[row,col] / A[pivot_row, col]) * A[pivot_row,:]
        pivot_row += 1
    return A