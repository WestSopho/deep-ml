import numpy as np


def row_normalize(counts: list[list[float]]) -> list[list[float]]:
    """Convert a count matrix into a row-stochastic probability matrix."""
    # Return a row-stochastic probability matrix as a list of lists
    # Edge cases: 0 matrix; row of 0's
    counts_mat = np.array(counts)
    return (counts / (np.sum(counts, axis=1, keepdims=True) + 1e-14)).tolist()