import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    m, _ = X.shape

    if method == 'batch':
        step = m
        
    elif method == 'stochastic':
        step = 1

    else:
        step = batch_size


    for epoch in range(n_epochs):
        for i in range(0, m, step):
            X_batch = X[i:i+step]
            y_batch = y[i:i+step]

            k = X_batch.shape[0]
            loss_gradient = (2 / k) * X_batch.T @ (X_batch @ weights - y_batch)

            weights = weights - learning_rate * loss_gradient

    return weights







