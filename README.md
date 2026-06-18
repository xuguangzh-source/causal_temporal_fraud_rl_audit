# Causal Temporal Fraud Detection with Budget-Aware Audit Optimization

A research prototype for financial fraud detection combining temporal modeling, causal inference signals, and budget-aware audit prioritization.

## Overview
This project simulates transaction networks and builds:
- Baseline: Logistic Regression on engineered features
- Improved: Causal-temporal risk scoring + adaptive audit policy

## Key Idea
Instead of treating fraud detection as pure classification, this framework:
- Models temporal behavior drift
- Incorporates causal risk proxies
- Optimizes limited audit resources

## Run
python experiments/run_experiment.py
