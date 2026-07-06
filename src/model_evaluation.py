"""
Model evaluation module.

Comprehensive evaluation metrics:
- AUROC with 95% CI (bootstrap)
- AUPRC
- Brier score
- Calibration curves
- Decision curve analysis
"""

import numpy as np
import pandas as pd
from sklearn.metrics import (
    roc_auc_score, average_precision_score, brier_score_loss,
    roc_curve, precision_recall_curve
)
from sklearn.calibration import calibration_curve
import matplotlib.pyplot as plt
from typing import Dict, Any


def bootstrap_ci(y_true, y_pred, metric_func, n_bootstrap=1000, alpha=0.05):
    """Calculate bootstrap confidence interval for a metric."""
    np.random.seed(42)
    scores = []

    for _ in range(n_bootstrap):
        indices = np.random.choice(len(y_true), len(y_true), replace=True)
        score = metric_func(y_true[indices], y_pred[indices])
        scores.append(score)

    lower = np.percentile(scores, alpha/2 * 100)
    upper = np.percentile(scores, (1 - alpha/2) * 100)
    return lower, upper


def evaluate_models(
    models: Dict[str, Any],
    X_test: pd.DataFrame,
    y_test: pd.Series
) -> Dict[str, Dict[str, float]]:
    """
    Evaluate all models with comprehensive metrics.

    Args:
        models: Dictionary of trained models
        X_test: Test features
        y_test: Test labels

    Returns:
        Dictionary of evaluation results for each model
    """
    results = {}

    for name, model in models.items():
        print(f"\nEvaluating {name}...")

        # Predictions
        y_pred_proba = model.predict_proba(X_test)[:, 1]

        # AUROC with 95% CI
        auroc = roc_auc_score(y_test, y_pred_proba)
        auroc_ci = bootstrap_ci(y_test.values, y_pred_proba, roc_auc_score)

        # AUPRC
        auprc = average_precision_score(y_test, y_pred_proba)

        # Brier score
        brier = brier_score_loss(y_test, y_pred_proba)

        results[name] = {
            'auroc': auroc,
            'auroc_ci_lower': auroc_ci[0],
            'auroc_ci_upper': auroc_ci[1],
            'auprc': auprc,
            'brier_score': brier
        }

        print(f"  AUROC: {auroc:.3f} (95% CI: {auroc_ci[0]:.3f}-{auroc_ci[1]:.3f})")
        print(f"  AUPRC: {auprc:.3f}")
        print(f"  Brier: {brier:.3f}")

    return results


if __name__ == "__main__":
    # Example usage
    import pickle

    with open('models/trained_models.pkl', 'rb') as f:
        models = pickle.load(f)

    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv')['mortality']

    results = evaluate_models(models, X_test, y_test)
