def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    # Write code here
    for step in range(steps): 
        y_pred = a * (x0 ** 2) + b * x0 + c 
        der = 2 * a *  x0 + b 
        x0 = x0 - lr * der 

    return x0
    pass