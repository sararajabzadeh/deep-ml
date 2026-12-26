import math
import numpy as np

# def sigmoid(x):
#     return 1 / (1 + math.exp(-x))

# def mse_fn(gt, probs):
#     n = len(gt)
#     differences = sum((a-b)**2 for a, b in zip(gt, probs))
#     return round((1/n) * differences, 4)

# def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    
#     probabilities = [round(sigmoid(sum(a*b
#     for a, b in zip(row, weights)) + bias), 4)
#     for row in features]
    
#     mse = mse_fn(labels, probabilities)

#     return probabilities, mse

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def mse_fn(labels, probs):
    return 1/(labels.size) * ((labels - probs).T @ (labels - probs))

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):

    features = np.array(features)
    weights = np.array(weights)
    labels = np.array(labels)

    probabilities = sigmoid(features @ weights + bias)

    mse = mse_fn(labels, probabilities)

    return np.round(probabilities, 4), np.round(mse, 4)
