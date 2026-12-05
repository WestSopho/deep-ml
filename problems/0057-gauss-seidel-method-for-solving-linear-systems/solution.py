import numpy as np

def gauss_seidel(A, b, n, x_ini=None):
    x_ini = np.zeros(b.shape) if x_ini is None else np.array(x_ini, dtype=float)
    n_rows, _ = A.shape

    for _ in range(n):
        for r_index in range(n_rows):
            x_ini[r_index] = (b[r_index] - np.dot(A[r_index, r_index + 1:] , x_ini[r_index + 1:]) - np.dot(A[r_index, :r_index], x_ini[:r_index])) / A[r_index, r_index]
    
    return x_ini