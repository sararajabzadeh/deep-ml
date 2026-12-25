import math
import numpy as np

def softmax(scores: list[float]) -> list[float]:
    scores = np.array(scores)
    scores_st = scores - np.max(scores)

    return np.exp(scores_st)/np.sum(np.exp(scores_st)).tolist()