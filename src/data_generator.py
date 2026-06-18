import numpy as np
import pandas as pd

def generate(n=2000, seed=42):
    np.random.seed(seed)
    user = np.random.randint(0, 50, n)
    amount = np.random.exponential(50, n)
    time = np.arange(n)
    hidden_risk = (amount > 60).astype(int) ^ (user % 7 == 0)
    fraud = (hidden_risk + (np.random.rand(n) > 0.95)).astype(int)
    df = pd.DataFrame({
        "user": user,
        "amount": amount,
        "time": time,
        "fraud": fraud
    })
    return df
