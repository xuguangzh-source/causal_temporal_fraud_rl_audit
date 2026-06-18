import pandas as pd

def build_features(df):
    df = df.copy()
    df["amount_z"] = (df["amount"] - df["amount"].mean()) / df["amount"].std()
    df["user_freq"] = df.groupby("user")["user"].transform("count")
    df["time_diff"] = df["time"].diff().fillna(0)
    return df
