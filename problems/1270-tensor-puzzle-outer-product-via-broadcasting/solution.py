import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # Return the outer product as a (m, n) numpy array
    # Edge cases: a or b are empty arrays
    if len(a) == 0 or len(b) == 0:
        raise ValueError("a or b are empty arrays")
    return a.reshape(-1, 1) * b