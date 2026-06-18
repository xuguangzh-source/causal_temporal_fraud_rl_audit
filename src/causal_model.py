import numpy as np

def causal_risk_score(df):
    score = (
        0.6 * (df["amount"] > df["amount"].quantile(0.8)).astype(int)
        + 0.4 * (df["user_freq"] > df["user_freq"].quantile(0.8)).astype(int)
    )
    return score.values
