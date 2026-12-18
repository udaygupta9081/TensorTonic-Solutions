import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    n = len(x)
    sum = 0
    for i in range(n): 
        sum += x[i] * p[i] * 1.0

    return sum
    pass