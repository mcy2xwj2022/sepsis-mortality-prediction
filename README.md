# Sepsis Mortality Prediction Using Machine Learning

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

## Overview

This repository contains the code and analysis pipeline for the research paper:

**"Machine Learning Models for Predicting In-Hospital Mortality in Sepsis Using Routine Inflammatory Laboratory Markers: A Retrospective Cohort Study"**

We developed and validated machine learning models (LightGBM, XGBoost, Logistic Regression) to predict in-hospital mortality in sepsis patients using routine inflammatory markers. The best model achieved an AUROC of 0.914 (95% CI 0.902-0.926).

## Key Features

- **High Performance**: AUROC 0.914 with LightGBM
- **Routine Markers**: Uses commonly available lab tests (CRP, PCT, NLR, SII)
- **Interpretability**: SHAP analysis for clinical decision support
- **Reproducible**: Complete pipeline from data preprocessing to model evaluation

## Repository Structure

```
sepsis-mortality-prediction/
├── README.md
├── LICENSE
├── requirements.txt
├── src/
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── model_training.py
│   ├── model_evaluation.py
│   ├── shap_analysis.py
│   └── utils.py
├── notebooks/
│   ├── 01_exploratory_analysis.ipynb
│   ├── 02_model_development.ipynb
│   └── 03_shap_interpretation.ipynb
├── config/
│   └── model_config.yaml
└── docs/
    ├── data_dictionary.md
    └── model_details.md
```

## Installation

```bash
# Clone the repository
git clone https://github.com/mcy2xwj/sepsis-mortality-prediction.git
cd sepsis-mortality-prediction

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

### 1. Data Preprocessing

```python
from src.data_preprocessing import preprocess_data
from src.feature_engineering import create_features

# Load and preprocess data
df = preprocess_data('path/to/your/data.csv')

# Create inflammatory marker features
df = create_features(df)
```

### 2. Model Training

```python
from src.model_training import train_models

# Train all three models with hyperparameter optimization
models = train_models(
    X_train, y_train,
    n_trials=50,  # Optuna trials
    cv_folds=5
)
```

### 3. Model Evaluation

```python
from src.model_evaluation import evaluate_models

# Comprehensive evaluation
results = evaluate_models(models, X_test, y_test)
print(f"LightGBM AUROC: {results['lightgbm']['auroc']:.3f}")
```

### 4. SHAP Interpretation

```python
from src.shap_analysis import generate_shap_plots

# Generate SHAP summary and dependence plots
generate_shap_plots(models['lightgbm'], X_test)
```

## Model Performance

| Model | AUROC (95% CI) | AUPRC | Brier Score |
|-------|----------------|-------|-------------|
| LightGBM | 0.914 (0.902-0.926) | 0.350 | 0.163 |
| XGBoost | 0.914 (0.901-0.928) | 0.348 | 0.165 |
| Logistic Regression | 0.909 (0.893-0.925) | 0.332 | 0.171 |

## Top 5 Predictive Features (SHAP)

1. Procalcitonin (PCT)
2. Age
3. Blood Urea Nitrogen (BUN)
4. Albumin
5. CRP/Albumin Ratio

## Data Requirements

The model requires the following routine laboratory markers:

- **Inflammatory markers**: CRP, PCT, WBC, Neutrophils, Lymphocytes
- **Composite indices**: NLR, SII, SIRI, CRP/Albumin ratio
- **Organ function**: BUN, Creatinine, Albumin, Bilirubin
- **Demographics**: Age, Sex
- **Vital signs**: Temperature, Heart Rate, Respiratory Rate

See [data_dictionary.md](docs/data_dictionary.md) for complete variable definitions.

## Citation

If you use this code in your research, please cite:

```bibtex
@article{sepsis_ml_2026,
  title={Machine Learning Models for Predicting In-Hospital Mortality in Sepsis Using Routine Inflammatory Laboratory Markers: A Retrospective Cohort Study},
  author={[Authors]},
  journal={[Journal]},
  year={2026},
  note={Under review}
}
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

For questions or data access requests, please contact:
- Email: mcy2xwj@outlook.com
- GitHub Issues: [Create an issue](https://github.com/mcy2xwj/sepsis-mortality-prediction/issues)

## Acknowledgments

- Baoshan District Hospital of Integrated Traditional Chinese and Western Medicine for data access
- Claude AI (Anthropic) for code optimization and manuscript editing

## Disclaimer

This model is for research purposes only and has not been validated for clinical use. Clinical decisions should not be made based solely on model predictions without appropriate medical oversight.
