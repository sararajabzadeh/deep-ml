import numpy as np

def shuffle_data(X, y, seed=None):
    if seed:
        np.random.seed(seed)
    
    n = X.shape[0]
    idx = np.random.permutation(n)

    return (X[idx], y[idx])