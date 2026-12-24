import math

def elu(x: list, alpha: float = 1.0) -> list:
    """
    Returns ELU applied elementwise to the input values.
    """
    # Write code here
    ans =[]
    n = len(x)
    for i in range(n): 
        if x[i] > 0: 
            ans.append(x[i])
        else: 
            ans.append(alpha * (math.exp(x[i]) - 1))

    return ans
    pass