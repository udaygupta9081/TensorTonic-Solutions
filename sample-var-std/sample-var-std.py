import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x) 
    sum = 0
    for i in range(n):
        sum += x[i]

    mean = sum/n

    com = 0
    for i in range(n):
         com += (x[i] - mean) ** 2

    var = com/(n-1)
    std = var ** 0.5

    result = {"variance" : var , "standard_deviation" : std}

    return result
    pass