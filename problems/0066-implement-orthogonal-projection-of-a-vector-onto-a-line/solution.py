import numpy as np


def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    # Return the projection as a Python vector
    # Edge cases: line is the 0-line
    vec = np.array(v)
    line = np.array(L)
    return (np.dot(vec, line) / np.dot(line, line) * line).tolist()