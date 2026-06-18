import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from data_generator import generate
from temporal_features import build_features
from baseline import train_baseline
from causal_model import causal_risk_score
from evaluation import evaluate
import numpy as np

df = generate()
df = build_features(df)

X = df[["amount", "amount_z", "user_freq"]]
y = df["fraud"]

model = train_baseline(X, y)
pred = model.predict(X)

baseline_metrics = evaluate(y, pred)

causal_scores = causal_risk_score(df)
causal_pred = (causal_scores > 0.5).astype(int)

causal_metrics = evaluate(y, causal_pred)

print("Baseline:", baseline_metrics)
print("Causal:", causal_metrics)
