import numpy as np

def dropout(
    x: list,
    p: float = 0.5,
    rng: np.random.Generator = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns (output, dropout_pattern) as NumPy arrays matching the shape of x.
    """
    # Write code here
    x_arr = np.asarray(x, dtype=float)
    if rng is not None:
        rnd = rng.random(x_arr.shape)
    else:
        rnd = np.random.random(x_arr.shape)
    mask = (rnd > p).astype(float)
    x_drop = (x_arr * mask) * (1 / (1 - p))
    mask = mask * (1 / (1 - p))
    return (x_drop, mask)
    pass