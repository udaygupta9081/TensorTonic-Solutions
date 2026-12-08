import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    # Your code here
    if max_len is None:
        max_len = max((len(seq) for seq in seqs), default=0)
    rows = len(seqs)
    first_val = next((seq[0] for seq in seqs if len(seq) > 0), pad_value)
    seqs_after_padding = np.zeros((rows, max_len),dtype=np.result_type(type(first_val), type(pad_value)))
    for i in range(rows):
        k = 0
        limit = min(len(seqs[i]), max_len)
        for j in range(limit):
          seqs_after_padding[i][j] = seqs[i][j]
          k += 1
        rem = max_len - limit
        for j in range(rem):
          seqs_after_padding[i][k] = pad_value
          k += 1

    return seqs_after_padding
    pass