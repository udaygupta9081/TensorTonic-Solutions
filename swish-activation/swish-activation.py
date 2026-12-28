import numpy as np

def swish(x: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as x.
    """
    # Write code here
    x = np.asarray(x,dtype = float)
    activation = []
    for i in range(len(x)): 
        sigmoid = 1/(1 + np.exp(-x[i]))
        res = x[i] * sigmoid
        activation.append(res)

    return np.array(activation)
    pass