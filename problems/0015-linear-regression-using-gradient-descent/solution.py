import numpy as np

def linear_regression_gradient_descent(X: np.ndarray, y: np.ndarray, alpha: float, iterations: int) -> np.ndarray:
    """
    Perform linear regression using gradient descent.

    Args:
        X: Feature matrix of shape (m, n) where first column is all ones (for intercept)
        y: Target vector of shape (m,)
        alpha: Learning rate
        iterations: Number of gradient descent iterations
    
    Returns:
        Learned weights as a 1D array of shape (n,)
    """
    m, n = X.shape
    y = y.reshape(-1, 1)  # Ensure y is a column vector
    theta = np.zeros((n, 1))  # Initialize weights to zeros

    # Your code here: implement gradient descent
    step = 0
    while step < iterations:

        loss = (1 / 2 * m) * (X @ theta - y).T @ (X @ theta - y)

        gradient = (1 / m) * X.T @ (X @ theta - y)

        new_theta = theta - alpha * gradient
        theta = new_theta
        step += 1

    return theta.flatten()


