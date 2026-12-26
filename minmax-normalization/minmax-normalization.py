import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    X = np.asarray(X, dtype=float)
    min=np.min(X,axis=axis,keepdims=True)
    max=np.max(X,axis=axis,keepdims=True)
    
    
    return (X - min) / np.maximum(max - min, eps)
    pass