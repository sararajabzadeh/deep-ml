import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.array(matrix)

    mode_int = 0
    if mode == 'row':
        mode_int = 1
    
    return np.mean(matrix, axis=mode_int)