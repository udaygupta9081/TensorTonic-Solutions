import math
import numpy as np

def gelu(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x_arr = np.asarray(x, dtype=float)
    erf_vec = np.vectorize(math.erf, otypes=[float])
    return 0.5 * x_arr * (1.0 + erf_vec(x_arr / math.sqrt(2.0)))
    pass