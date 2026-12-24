import numpy as np

def check_positive_definite(matrix: list) -> dict:
    """
    Check if a matrix is positive definite and compute its eigenvalues.
    
    Args:
        matrix: A 2D list representing a square matrix
        
    Returns:
        dict with 'is_positive_definite' (bool) and 'eigenvalues' (list of floats sorted ascending)
    """
    # Edge cases: matrix is list of lists; 1x1 matrix; nonsymmetric matrix.
    mat = np.array(matrix).astype(float)
    if np.all(mat == mat.T):
        eigenvalues = np.round(np.linalg.eigvalsh(matrix), 4)
        return {'is_positive_definite': True if eigenvalues[0] > 1e-10 else False, 'eigenvalues': eigenvalues.tolist()}
    eigenvalues = np.sort(np.round(np.linalg.eigvals(matrix).real, 4)).tolist()
    return {'is_positive_definite': False, 'eigenvalues': eigenvalues}
    