from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x = sorted(x)
    counts = Counter(x)
    max_freq = max(counts.values())
    
    mode = float(next(k for k, v in counts.items() if v == max_freq))
    median = 0
    mid = len(x)//2
    if(len(x) % 2 == 0): 
        median = (x[mid-1] + x[mid])/2
    else: 
        median = x[mid]

    mean = 0
    sum = 0
    for i in range(len(x)): 
        sum += x[i]

    mean = sum / len(x)

    return {"mean" : mean , "median" : median, "mode" : mode}
    pass