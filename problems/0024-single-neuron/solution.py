import math

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def mse_fn(gt, probs):
    n = len(gt)
    differences = sum((a-b)**2 for a, b in zip(gt, probs))
    return round((1/n) * differences, 4)

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    
    probabilities = [round(sigmoid(sum(a*b
    for a, b in zip(row, weights)) + bias), 4)
    for row in features]
    
    mse = mse_fn(labels, probabilities)

    return probabilities, mse