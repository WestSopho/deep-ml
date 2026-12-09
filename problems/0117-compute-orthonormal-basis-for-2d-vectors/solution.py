import numpy as np


def orthonormal_basis(vectors: list[list[float]], tol: float = 1e-10) -> list[np.ndarray]:
    # Return an orthonormal basis as a list of numpy arrays
    # Edge cases: norm < tol (linerly dependent); no vectors; 
    if len(vectors) == 0:
        return []
    orthogonal_basis = []

    for i in range(len(vectors)):
        vec = np.array(vectors[i])
        projections = np.zeros(vec.shape)
        for j in range(i):
            line = np.array(vectors[j])
            projections += ((line @ vec)/(line @ line)) * line
        unnormalized = vec - projections
        norm = np.linalg.norm(unnormalized)
        if norm <= tol:
            continue
        orthogonal_basis.append(unnormalized / norm)
    return orthogonal_basis