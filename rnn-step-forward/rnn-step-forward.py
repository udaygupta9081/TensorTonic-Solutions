import numpy as np
import math

def rnn_step_forward(x_t: list, h_prev: list, Wx: list, Wh: list, b: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (H,).
    """
    # Write code here
    h = []
    for i in range(len(b)): 
        total = b[i]
        for j in range(len(x_t)): 
            total += x_t[j] * Wx[j][i]
        for j in range(len(h_prev)): 
            total += h_prev[j] * Wh[j][i]
        h.append(math.tanh(total))
    return np.array(h)
    pass