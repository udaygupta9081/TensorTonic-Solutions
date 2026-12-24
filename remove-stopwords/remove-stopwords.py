import numpy as np
def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    # Write code here
    refined = []
    for i in range(len(tokens)): 
        if tokens[i] not in stopwords: 
            refined.append(tokens[i])

    return refined
    pass