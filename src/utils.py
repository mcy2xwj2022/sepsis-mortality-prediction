"""Utility functions for the sepsis mortality prediction project."""

import pandas as pd
import numpy as np
import pickle
from typing import Any


def save_model(model: Any, filepath: str):
    """Save trained model to disk."""
    with open(filepath, 'wb') as f:
        pickle.dump(model, f)
    print(f"Model saved to {filepath}")


def load_model(filepath: str) -> Any:
    """Load trained model from disk."""
    with open(filepath, 'rb') as f:
        model = pickle.load(f)
    print(f"Model loaded from {filepath}")
    return model


def print_dataset_summary(df: pd.DataFrame):
    """Print summary statistics of the dataset."""
    print(f"\nDataset Summary:")
    print(f"  Total records: {len(df)}")
    print(f"  Features: {df.shape[1]}")
    print(f"  Missing values: {df.isnull().sum().sum()}")

    if 'mortality' in df.columns:
        mortality_rate = df['mortality'].mean() * 100
        print(f"  Mortality rate: {mortality_rate:.2f}%")
        print(f"  Deaths: {df['mortality'].sum()}")
        print(f"  Survivors: {(~df['mortality'].astype(bool)).sum()}")
