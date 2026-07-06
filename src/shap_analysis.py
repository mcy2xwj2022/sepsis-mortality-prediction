"""
SHAP analysis module for model interpretability.

Generates:
- SHAP summary plots
- SHAP dependence plots
- Feature importance rankings
"""

import shap
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from typing import Any


def calculate_shap_values(model: Any, X: pd.DataFrame) -> shap.Explanation:
    """
    Calculate SHAP values for the model.

    Args:
        model: Trained model
        X: Feature data

    Returns:
        SHAP Explanation object
    """
    explainer = shap.TreeExplainer(model)
    shap_values = explainer(X)
    return shap_values


def plot_shap_summary(shap_values: shap.Explanation, save_path: str = None):
    """Generate SHAP summary plot."""
    plt.figure(figsize=(10, 8))
    shap.summary_plot(shap_values, show=False)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"SHAP summary plot saved to {save_path}")
    else:
        plt.show()


def plot_shap_dependence(
    shap_values: shap.Explanation,
    feature: str,
    save_path: str = None
):
    """Generate SHAP dependence plot for a specific feature."""
    plt.figure(figsize=(8, 6))
    shap.dependence_plot(feature, shap_values.values, shap_values.data, show=False)
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"SHAP dependence plot saved to {save_path}")
    else:
        plt.show()


def get_feature_importance(shap_values: shap.Explanation, top_n: int = 10) -> pd.DataFrame:
    """
    Get top N most important features based on mean absolute SHAP values.

    Args:
        shap_values: SHAP Explanation object
        top_n: Number of top features to return

    Returns:
        DataFrame with feature names and importance scores
    """
    importance = np.abs(shap_values.values).mean(axis=0)
    feature_names = shap_values.feature_names

    importance_df = pd.DataFrame({
        'feature': feature_names,
        'importance': importance
    }).sort_values('importance', ascending=False).head(top_n)

    return importance_df


def generate_shap_plots(model: Any, X: pd.DataFrame, output_dir: str = 'figures/'):
    """
    Generate all SHAP plots.

    Args:
        model: Trained model
        X: Feature data
        output_dir: Directory to save plots
    """
    print("Calculating SHAP values...")
    shap_values = calculate_shap_values(model, X)

    # Summary plot
    plot_shap_summary(shap_values, save_path=f'{output_dir}shap_summary.png')

    # Top 5 features importance
    importance_df = get_feature_importance(shap_values, top_n=5)
    print("\nTop 5 most important features:")
    print(importance_df)

    # Dependence plots for top 3 features
    for feature in importance_df['feature'].head(3):
        plot_shap_dependence(
            shap_values,
            feature,
            save_path=f'{output_dir}shap_dependence_{feature}.png'
        )

    print(f"\nAll SHAP plots saved to {output_dir}")


if __name__ == "__main__":
    import pickle

    with open('models/lightgbm_model.pkl', 'rb') as f:
        model = pickle.load(f)

    X_test = pd.read_csv('data/X_test.csv')
    generate_shap_plots(model, X_test)
