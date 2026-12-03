import numpy as np


def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    # Return the solution vector x as a Python list
    # Edge cases: A not square; A is singular;  A 0-rank;
    x = np.zeros(b.shape)
    S = np.diag(np.diag(A))
    T = S - A
    for iter in range(n):
        x = (T @ x.reshape(-1, 1) + b.reshape(-1 , 1)) / np.diag(S).reshape(-1, 1)
    return np.round(x, 4).T[0]