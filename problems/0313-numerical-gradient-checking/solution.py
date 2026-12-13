import numpy as np

def numerical_gradient_check(f, x, analytical_grad, epsilon=1e-7):
    """
    Perform numerical gradient checking using centered finite differences.
    
    Args:
        f: A function that takes a numpy array and returns a scalar
        x: numpy array, the point at which to check gradient
        analytical_grad: numpy array, the analytically computed gradient
        epsilon: float, small value for finite difference approximation
    
    Returns:
        tuple: (numerical_grad, relative_error)
    """
    num_grad = np.zeros_like(x)
    for i in range(len(x)):
        old_val = x[i]

        x[i] = old_val + epsilon
        fx_plus = f(x)

        x[i] = old_val - epsilon
        fx_minus = f(x)
        
        num_grad[i] = (fx_plus - fx_minus) / (2 * epsilon)
        x[i] = old_val

        # print(num_grad)
    denom = np.linalg.norm(num_grad) + np.linalg.norm(analytical_grad)
    rel_error = 0.0 if denom == 0 else np.linalg.norm(num_grad - analytical_grad) / denom

    return num_grad, rel_error


