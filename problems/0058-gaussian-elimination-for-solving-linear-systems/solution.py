import numpy as np

def gaussian_elimination(A, b):
    """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix
    :param b: Right-hand side vector
    :return: Solution vector x
    """
    aug_mat = np.hstack((A.astype(float), b.reshape(-1, 1)))
    n_rows, n_cols = A.shape
    pivot_row = 0
    tol = 1e-14

    for col in range(n_cols):
        found = pivot_row + np.nonzero(np.abs(aug_mat[pivot_row:,col]) > tol)[0]
        if len(found) == 0:
            continue
        max_pivot = np.max(found)
        aug_mat[[max_pivot, pivot_row]] = aug_mat[[pivot_row, max_pivot]]
        for row in range(pivot_row + 1, n_rows):
            aug_mat[row,:] -= (aug_mat[row, col] / aug_mat[pivot_row, col]) * aug_mat[pivot_row,:]
        pivot_row += 1
    return (np.linalg.inv(aug_mat[:,:n_rows]) @ aug_mat[:,n_rows:]).reshape(1, n_cols)[0]