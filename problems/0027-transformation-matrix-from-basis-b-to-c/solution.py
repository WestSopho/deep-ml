import numpy as np


def transform_basis(B: list[list[int]], C: list[list[int]]) -> list[list[float]]:
    # Return change-of-basis matrix as list of lists.
    # Edge cases: C is not invertible.
    return np.linalg.solve(C, B).tolist()