"""
Data preprocessing module for sepsis mortality prediction.

This module handles:
- Missing value imputation
- Outlier detection and handling
- Data type conversion
- Basic data validation
"""

import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
from typing import Tuple, Optional


def load_data(filepath: str) -> pd.DataFrame:
    """
    Load raw data from CSV file.

    Args:
        filepath: Path to the CSV file

    Returns:
        DataFrame with raw data
    """
    df = pd.read_csv(filepath)
    print(f"Loaded {len(df)} records from {filepath}")
    return df


def handle_missing_values(df: pd.DataFrame, strategy: str = 'median') -> pd.DataFrame:
    """
    Handle missing values using specified imputation strategy.

    Args:
        df: Input DataFrame
        strategy: Imputation strategy ('mean', 'median', 'most_frequent')

    Returns:
        DataFrame with imputed values
    """
    numeric_cols = df.select_dtypes(include=[np.number]).columns

    imputer = SimpleImputer(strategy=strategy)
    df[numeric_cols] = imputer.fit_transform(df[numeric_cols])

    return df


def remove_outliers(df: pd.DataFrame, columns: list, n_std: float = 3.0) -> pd.DataFrame:
    """
    Remove outliers using z-score method.

    Args:
        df: Input DataFrame
        columns: List of columns to check for outliers
        n_std: Number of standard deviations for outlier threshold

    Returns:
        DataFrame with outliers removed
    """
    df_clean = df.copy()

    for col in columns:
        mean = df_clean[col].mean()
        std = df_clean[col].std()
        df_clean = df_clean[
            (df_clean[col] >= mean - n_std * std) &
            (df_clean[col] <= mean + n_std * std)
        ]

    print(f"Removed {len(df) - len(df_clean)} outlier records")
    return df_clean


def preprocess_data(
    filepath: str,
    imputation_strategy: str = 'median',
    remove_outliers_flag: bool = True,
    outlier_columns: Optional[list] = None
) -> pd.DataFrame:
    """
    Complete preprocessing pipeline.

    Args:
        filepath: Path to raw data CSV
        imputation_strategy: Strategy for missing value imputation
        remove_outliers_flag: Whether to remove outliers
        outlier_columns: Columns to check for outliers (if None, uses all numeric)

    Returns:
        Preprocessed DataFrame ready for feature engineering
    """
    # Load data
    df = load_data(filepath)

    # Handle missing values
    df = handle_missing_values(df, strategy=imputation_strategy)

    # Remove outliers if requested
    if remove_outliers_flag:
        if outlier_columns is None:
            outlier_columns = df.select_dtypes(include=[np.number]).columns.tolist()
        df = remove_outliers(df, columns=outlier_columns)

    print(f"Preprocessing complete. Final dataset: {len(df)} records")
    return df


if __name__ == "__main__":
    # Example usage
    df = preprocess_data('data/raw_data.csv')
    df.to_csv('data/preprocessed_data.csv', index=False)
    print("Preprocessed data saved.")
