import torch

def neuron_backward(inputs: torch.Tensor, weights: torch.Tensor, bias: torch.Tensor, upstream_gradient: torch.Tensor) -> tuple:
    """
    Returns a tuple of tensors: output, input gradients, weight gradients, bias gradient.
    """

    a = bias + torch.sum(weights @ inputs)
    y = torch.tanh(a)
    gamma = upstream_gradient * (1 - torch.square(y))
    input_gradients = gamma * weights
    weight_gradients = gamma * inputs
    bias_gradients = gamma 
    return (y,input_gradients,weight_gradients,bias_gradients)
    pass
