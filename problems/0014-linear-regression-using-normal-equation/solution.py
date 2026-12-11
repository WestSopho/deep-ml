import numpy as np


def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Return coefficients as a Python list
    # Edge cases: integer lists; X.T @ X is singular.
    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)
    return np.round(np.linalg.solve(X.T @ X, X.T @ y), 4).tolist()