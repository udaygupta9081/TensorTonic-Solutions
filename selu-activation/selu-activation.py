import math

def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    # Write code here
    lemda = 1.0507
    alpha = 1.6733
    ans = [] 
    for val in x:
        if val > 0: 
            ans.append(val * lemda)
        else: 
            ans.append(lemda * alpha * (math.exp(val) - 1))

    return ans
    pass