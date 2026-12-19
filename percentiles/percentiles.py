import numpy as np
import math

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns a NumPy array of percentiles.
    """
    # Write code here
    x = sorted(x)
    p = []
    n = len(x)
    m = len(q)
    for i in range(m): 
        r = (q[i]/100) * (n-1)

        l = math.floor(r)
        u = math.ceil(r) 
        w = r - l

        val = (1 - w) * x[l] + w * x[u]
        p.append(val)

    return np.array(p,dtype = float)
    pass