def linear_layer_forward(X: list, W: list, b: list) -> list:
    """
    Returns the affine transformation for every input row.
    """
    # Write code here
    y = []
    num_samples = len(X)
    num_features_in = len(W)
    num_features_out = len(W[0]) if W else 0

    for i in range(num_samples):
        row = []
        for j in range(num_features_out):
            total = 0.0
            for k in range(num_features_in):
                total += X[i][k] * W[k][j]
            row.append(total + b[j])
        y.append(row)

    return y
    pass