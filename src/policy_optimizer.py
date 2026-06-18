import numpy as np

def select_for_audit(scores, budget=100):
    idx = np.argsort(scores)[::-1]
    return idx[:budget]
