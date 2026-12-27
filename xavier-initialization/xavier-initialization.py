import math

def xavier_initialization(W: list, fan_in: int, fan_out: int) -> list:
    """
    Returns the weights mapped to the Xavier uniform range.
    """
    # Write code here
    y = []
    L = math.sqrt(6/(fan_in + fan_out))
    for i in range(len(W)): 
        row = []
        for j in range(len(W[i])): 
            row.append(W[i][j] * 2 * L - L)

        y.append(row)
    return y
    pass