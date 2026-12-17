import numpy as np

def adam_step(
    param: list,
    grad: list,
    m: list,
    v: list,
    t: int,
    lr: float = 1e-3,
    beta1: float = 0.9,
    beta2: float = 0.999,
    eps: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (param_new, m_new, v_new) as NumPy arrays.
    """
    # Write code here
    m_new = []
    v_new = []
    param_new = []
    grad_new = np.array(grad)
    for i in range(len(param)): 
        m_t = beta1 * m[i] + (1.0 - beta1) * grad_new[i]
        v_t = beta2 * v[i] + (1.0 - beta2) * (grad_new[i] ** 2)
        m_b = m_t / (1.0 - beta1 ** t)
        v_b = v_t / (1.0 - beta2 ** t)
        param_new.append(param[i] - lr * m_b / ((v_b ** 0.5) + eps))
        m_new.append(m_t)
        v_new.append(v_t)
    return np.array(param_new),np.array(m_new),np.array(v_new)