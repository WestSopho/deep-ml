import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    """Row-major flatten of 2-D array A without reshape/ravel."""
    n_rows, n_cols = A.shape
    out = np.zeros(A.size)
    for row in np.arange(0, n_rows):
        out[(row * n_cols) + np.arange(n_cols)] = A[np.ones(n_cols, dtype=int) * row, np.arange(n_cols)]
    return out