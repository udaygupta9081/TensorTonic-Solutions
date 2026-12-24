import numpy as np

def tanh(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x_arr = np.asarray(x, dtype=float)
    num = np.exp(x_arr) - np.exp(-x_arr)
    den = np.exp(x_arr) + np.exp(-x_arr)
    return num / den
    pass