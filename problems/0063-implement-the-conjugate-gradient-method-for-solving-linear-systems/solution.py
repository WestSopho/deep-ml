import numpy as np

def conjugate_gradient(A, b, n, x0=None, tol=1e-8):
    """
    Solve the system Ax = b using the Conjugate Gradient method.

    :param A: Symmetric positive-definite matrix
    :param b: Right-hand side vector
    :param n: Maximum number of iterations
    :param x0: Initial guess for solution (default is zero vector)
    :param tol: Convergence tolerance
    :return: Solution vector x
    """
    # Return solution vector as a Python list
    # Edge cases: n=0; x0 is None; A is nonsingular; residual is less than tol; A, b is an int matrix
    A = A.astype(float)
    x_n = np.zeros(b.shape) if x0 is None else x0
    r_n = b - A @ x_n
    d_n = r_n.copy()

    for _ in range(n):
        alpha_n = np.dot(r_n, r_n) / (d_n.T @ A @ d_n)
        x_n += alpha_n * d_n
        r_n_minus_one = r_n.copy()
        r_n = r_n_minus_one - alpha_n * A @ d_n
        if np.linalg.norm(r_n) <= tol:
            break
        beta_n = np.dot(r_n, r_n) / np.dot(r_n_minus_one, r_n_minus_one) 
        d_n = r_n + beta_n * d_n
    return x_n