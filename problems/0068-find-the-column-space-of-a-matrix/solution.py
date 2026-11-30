import numpy as np

def matrix_image(A):
    # Return the column space of A as a numpy matrix
    # Edge cases: 0's as pivots; zero matrix; zero vector; 
    tol = 1e-10
    A_int = A.copy()
    A = A.astype(float)
    n_rows, n_cols = A.shape
    pivot_row = 0
    columns = []
    for col in range(n_cols):
        found = pivot_row + np.nonzero(np.abs(A[pivot_row:,col]) > tol)[0]
        if len(found) == 0:
            continue
        A[[found[0], pivot_row]] = A[[pivot_row, found[0]]]
        for row in range(pivot_row + 1, n_rows):
            A[row,:] -= (A[row,col] / A[pivot_row,col]) * A[pivot_row,:]
        pivot_row += 1
        columns.append(col)
    return A_int[:, columns]
