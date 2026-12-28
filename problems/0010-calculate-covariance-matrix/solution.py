import numpy as np


def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Returns the covariate matrix as list of lists of floats
    # Edge cases: vectors as list of lists of integers
    matrix = np.array(vectors, dtype=float)
    centered = matrix - np.mean(matrix, axis=1, keepdims=True)
    return ((1 / (centered.shape[1] - 1)) * (centered @ centered.T)).tolist()
