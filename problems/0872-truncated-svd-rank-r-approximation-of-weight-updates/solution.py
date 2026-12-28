import numpy as np

def low_rank_approximation(delta_W: np.ndarray, r: int) -> list:
    """
    Compute the best rank-r approximation of delta_W via truncated SVD.

    Args:
        delta_W: matrix of shape (m, n)
        r: target rank (1 <= r <= min(m, n))

    Returns:
        The rank-r approximation as a nested Python list of shape (m, n).
    """
    # Edge cases: same singular values, r is greater or equal than rk(delta_W)
    U, S, Vh = np.linalg.svd(delta_W)
    rank = np.sum(S > 1e-10)
    if r >= rank:
        return delta_W
    best = np.zeros_like(delta_W)
    for i in range(r):
        best += S[i] * (U[:, i].reshape(-1, 1) @ Vh[i, :].reshape(1, -1))
    return best.tolist()