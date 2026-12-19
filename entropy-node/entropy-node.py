import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    n = len(y)
    if n == 0: 
        return 0.0

    _, counts = np.unique(y, return_counts=True)
    probs = counts / n
    
    entropy = -np.sum(probs * np.log2(probs))
    return float(entropy)
    pass