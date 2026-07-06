"""
Feature engineering module for inflammatory marker indices.

Creates composite inflammatory indices:
- NLR (Neutrophil-to-Lymphocyte Ratio)
- SII (Systemic Immune-Inflammation Index)
- SIRI (Systemic Inflammatory Response Index)
- CRP/Albumin Ratio
"""

import pandas as pd
import numpy as np


def calculate_nlr(df: pd.DataFrame) -> pd.Series:
    """Calculate Neutrophil-to-Lymphocyte Ratio."""
    return df['neutrophil_count'] / df['lymphocyte_count']


def calculate_sii(df: pd.DataFrame) -> pd.Series:
    """
    Calculate Systemic Immune-Inflammation Index.
    SII = (Platelet × Neutrophil) / Lymphocyte
    """
    return (df['platelet_count'] * df['neutrophil_count']) / df['lymphocyte_count']


def calculate_siri(df: pd.DataFrame) -> pd.Series:
    """
    Calculate Systemic Inflammatory Response Index.
    SIRI = (Neutrophil × Monocyte) / Lymphocyte
    """
    return (df['neutrophil_count'] * df['monocyte_count']) / df['lymphocyte_count']


def calculate_crp_albumin_ratio(df: pd.DataFrame) -> pd.Series:
    """Calculate CRP/Albumin Ratio."""
    return df['crp'] / df['albumin']


def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create all inflammatory marker features.

    Args:
        df: DataFrame with raw laboratory values

    Returns:
        DataFrame with additional composite indices
    """
    df = df.copy()

    # Create composite indices
    df['nlr'] = calculate_nlr(df)
    df['sii'] = calculate_sii(df)
    df['siri'] = calculate_siri(df)
    df['crp_albumin_ratio'] = calculate_crp_albumin_ratio(df)

    # Handle infinite values (division by zero)
    df.replace([np.inf, -np.inf], np.nan, inplace=True)

    print(f"Created 4 composite inflammatory indices")
    return df


if __name__ == "__main__":
    # Example usage
    df = pd.read_csv('data/preprocessed_data.csv')
    df = create_features(df)
    df.to_csv('data/features_data.csv', index=False)
    print("Feature engineering complete.")
