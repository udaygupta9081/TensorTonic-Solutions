import numpy as np

def _sigmoid(z: np.ndarray) -> np.ndarray:
    """
    Returns elementwise sigmoid values.
    """
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X: np.ndarray, y: np.ndarray, lr: float = 0.1, steps: int = 1000) -> tuple[np.ndarray, float]:
    """
    Returns the trained weights and bias as (w, b).
    """
    rows,cols = X.shape
    w = np.zeros(cols)
    b = 0.0
    # Write code here
    for i in range(steps):
        y_pred = _sigmoid(np.dot(X, w) + b)
        # eps = 1e-15  
        # y_pred_clipped = np.clip(y_pred, eps, 1 - eps)
        # first = (1 / rows) * np.dot(y, np.log(y_pred_clipped))
        # second = (1 / rows) * np.dot((1 - y), np.log(1 - y_pred_clipped))
        # loss = -(first + second)
        dw = -(1/rows) * (np.dot(X.T,(y - y_pred)))
        db = -(1/rows) * (np.sum(y - y_pred))
        w = w - lr * dw 
        b = b - lr * db 

    return w,b
    pass