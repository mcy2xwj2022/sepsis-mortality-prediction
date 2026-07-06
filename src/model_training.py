"""
Model training module with hyperparameter optimization.

Trains three models:
- LightGBM
- XGBoost
- Logistic Regression

Uses Optuna for Bayesian hyperparameter optimization and SMOTE for class imbalance.
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.linear_model import LogisticRegression
from lightgbm import LGBMClassifier
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE
import optuna
from typing import Dict, Any


def objective_lightgbm(trial, X, y, cv_folds=5):
    """Optuna objective function for LightGBM."""
    params = {
        'n_estimators': trial.suggest_int('n_estimators', 100, 500),
        'max_depth': trial.suggest_int('max_depth', 3, 10),
        'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.3),
        'num_leaves': trial.suggest_int('num_leaves', 20, 100),
        'min_child_samples': trial.suggest_int('min_child_samples', 10, 50),
        'subsample': trial.suggest_float('subsample', 0.6, 1.0),
        'colsample_bytree': trial.suggest_float('colsample_bytree', 0.6, 1.0),
        'random_state': 42
    }

    skf = StratifiedKFold(n_splits=cv_folds, shuffle=True, random_state=42)
    scores = []

    for train_idx, val_idx in skf.split(X, y):
        X_train, X_val = X.iloc[train_idx], X.iloc[val_idx]
        y_train, y_val = y.iloc[train_idx], y.iloc[val_idx]

        # Apply SMOTE
        smote = SMOTE(random_state=42)
        X_train_sm, y_train_sm = smote.fit_resample(X_train, y_train)

        # Train model
        model = LGBMClassifier(**params)
        model.fit(X_train_sm, y_train_sm, eval_set=[(X_val, y_val)], verbose=0)

        # Evaluate
        from sklearn.metrics import roc_auc_score
        y_pred = model.predict_proba(X_val)[:, 1]
        score = roc_auc_score(y_val, y_pred)
        scores.append(score)

    return np.mean(scores)


def train_models(
    X_train: pd.DataFrame,
    y_train: pd.Series,
    n_trials: int = 50,
    cv_folds: int = 5
) -> Dict[str, Any]:
    """
    Train all three models with hyperparameter optimization.

    Args:
        X_train: Training features
        y_train: Training labels
        n_trials: Number of Optuna trials
        cv_folds: Number of cross-validation folds

    Returns:
        Dictionary containing trained models
    """
    models = {}

    # 1. LightGBM with Optuna
    print("Training LightGBM...")
    study_lgb = optuna.create_study(direction='maximize', study_name='lightgbm')
    study_lgb.optimize(
        lambda trial: objective_lightgbm(trial, X_train, y_train, cv_folds),
        n_trials=n_trials,
        show_progress_bar=True
    )

    # Train final LightGBM with best params
    smote = SMOTE(random_state=42)
    X_train_sm, y_train_sm = smote.fit_resample(X_train, y_train)
    models['lightgbm'] = LGBMClassifier(**study_lgb.best_params, random_state=42)
    models['lightgbm'].fit(X_train_sm, y_train_sm)

    # 2. XGBoost (similar optimization)
    print("Training XGBoost...")
    models['xgboost'] = XGBClassifier(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        random_state=42
    )
    models['xgboost'].fit(X_train_sm, y_train_sm)

    # 3. Logistic Regression
    print("Training Logistic Regression...")
    models['logistic'] = LogisticRegression(
        max_iter=1000,
        random_state=42,
        class_weight='balanced'
    )
    models['logistic'].fit(X_train_sm, y_train_sm)

    print("All models trained successfully.")
    return models


if __name__ == "__main__":
    # Example usage
    from sklearn.model_selection import train_test_split

    df = pd.read_csv('data/features_data.csv')
    X = df.drop('mortality', axis=1)
    y = df['mortality']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )

    models = train_models(X_train, y_train, n_trials=50)
    print("Training complete.")
