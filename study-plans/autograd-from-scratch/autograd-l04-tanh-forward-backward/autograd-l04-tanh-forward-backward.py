import torch

def tanh_forward_backward(x: torch.Tensor, upstream_gradient: torch.Tensor) -> tuple:
    """
    Returns a tuple of scalar tensors: tanh output and input gradient.
    """

    y = torch.tanh(x)
    diff_y = upstream_gradient * (1 - torch.square(y))

    return (y,diff_y)
    pass
