import math

def softmax(scores: list[float]) -> list[float]:
    max_score = max(scores)
    exps = [math.exp(x - max_score) for x in scores]


    return [e/sum(exps) for e in exps]