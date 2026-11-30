import numpy as np


def row_normalize(counts: list[list[float]]) -> list[list[float]]:
    """Convert a count matrix into a row-stochastic probability matrix."""
    # Return row-normalized matrix as a list of lists
    # Edge cases: 0 matrix; row of 0's; more rows; more cols
    counts_mat = np.array(counts)
    row_sum = np.sum(counts_mat, axis=1, keepdims=True)
    row_sum[row_sum == 0] = 1
    return (counts_mat / row_sum).tolist()