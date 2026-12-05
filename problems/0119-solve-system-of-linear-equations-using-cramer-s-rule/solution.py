import numpy as np

def cramers_rule(A, b):
    # Return the solution vector
    # Edge cases: det(A) = 0; 1x1 system; empty A or b;
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    det_a = np.linalg.det(A)
    if np.isclose(det_a, 0):
        return -1
    x = np.zeros(b.shape)
    for col in range(A.shape[0]):
        B = np.hstack((A[:, :col], b.reshape(-1, 1), A[:, col + 1:]))
        x[col] = np.linalg.det(B) / det_a
    return x
    