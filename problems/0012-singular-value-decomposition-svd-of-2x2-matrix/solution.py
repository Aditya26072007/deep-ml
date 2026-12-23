import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix using one Jacobi rotation.
    
    Args:
        A: A 2x2 numpy array
    
    Returns:
        Tuple (U, S, Vt) where A â U @ diag(S) @ Vt
    """
    # Compute A^T @ A (symmetric, positive semi-definite)
    AtA = A.T @ A
    
    # Compute Jacobi rotation angle to diagonalize AtA
    # (arctan2 also covers equal diagonal entries and puts the larger singular value first)
    theta = 0.5 * np.arctan2(2 * AtA[0, 1], AtA[0, 0] - AtA[1, 1])
    
    # Build rotation matrix R
    c, s = np.cos(theta), np.sin(theta)
    R = np.array([[c, -s], [s, c]])
    
    # Diagonalize: D = R^T @ AtA @ R
    D = R.T @ AtA @ R
    
    # V is the rotation matrix
    V = R
    
    # Singular values are square roots of diagonal elements
    S = np.sqrt(np.array([D[0, 0], D[1, 1]]))
    
    # Compute U = A @ V @ S^(-1), handling near-zero singular values
    S_inv = np.diag([1/S[0] if S[0] > 1e-10 else 0, 1/S[1] if S[1] > 1e-10 else 0])
    U = A @ V @ S_inv
    
    return (U, S, V.T)