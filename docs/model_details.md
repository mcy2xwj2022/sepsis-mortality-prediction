# Model Details

## Model Architecture

### 1. LightGBM (Best Performing Model)

**Hyperparameters (Optimized via Optuna):**
- n_estimators: 300
- max_depth: 7
- learning_rate: 0.05
- num_leaves: 64
- min_child_samples: 20
- subsample: 0.8
- colsample_bytree: 0.8
- random_state: 42

**Performance:**
- AUROC: 0.914 (95% CI: 0.902-0.926)
- AUPRC: 0.350
- Brier Score: 0.163

### 2. XGBoost

**Hyperparameters:**
- n_estimators: 300
- max_depth: 6
- learning_rate: 0.05
- subsample: 0.8
- colsample_bytree: 0.8
- random_state: 42

**Performance:**
- AUROC: 0.914 (95% CI: 0.901-0.928)
- AUPRC: 0.348
- Brier Score: 0.165

### 3. Logistic Regression

**Hyperparameters:**
- max_iter: 1000
- class_weight: 'balanced'
- random_state: 42

**Performance:**
- AUROC: 0.909 (95% CI: 0.893-0.925)
- AUPRC: 0.332
- Brier Score: 0.171

## Training Strategy

### Class Imbalance Handling

The dataset exhibits severe class imbalance (19,769 survivors : 760 deaths, ratio 26:1).

**SMOTE (Synthetic Minority Over-sampling Technique):**
- Applied within each cross-validation fold
- Resampling ratio: 1:1 (balanced classes)
- k_neighbors: 5
- Only applied to training data, not validation/test data

### Cross-Validation

**5-Fold Stratified Cross-Validation:**
- Maintains class distribution in each fold
- Random state: 42 for reproducibility
- Metrics averaged across all folds

### Hyperparameter Optimization

**Optuna Bayesian Optimization:**
- Number of trials: 50
- Optimization metric: AUROC
- Pruning: Median pruner for early stopping
- Search space: Tree-based models (depth, leaves, learning rate, etc.)

## Feature Importance (SHAP Analysis)

### Top 10 Features by Mean Absolute SHAP Value

| Rank | Feature | Mean |SHAP| | Clinical Interpretation |
|------|---------|-------------|-------------------------|
| 1 | Procalcitonin (PCT) | 0.142 | Bacterial infection severity marker |
| 2 | Age | 0.089 | Physiological reserve and comorbidity proxy |
| 3 | Blood Urea Nitrogen (BUN) | 0.076 | Renal function and volume status |
| 4 | Albumin | 0.068 | Nutritional status and inflammation |
| 5 | CRP/Albumin Ratio | 0.061 | Combined inflammatory-nutritional index |
| 6 | Neutrophil-to-Lymphocyte Ratio (NLR) | 0.054 | Immune dysregulation |
| 7 | Creatinine | 0.049 | Renal function |
| 8 | Systemic Immune-Inflammation Index (SII) | 0.043 | Systemic inflammation |
| 9 | C-Reactive Protein (CRP) | 0.038 | Acute phase response |
| 10 | White Blood Cell Count (WBC) | 0.035 | Infection response |

### SHAP Interaction Effects

Key interactions identified:
- **PCT × Age**: Higher PCT values more predictive in elderly patients
- **BUN × Creatinine**: Synergistic effect on mortality risk
- **CRP/Albumin × NLR**: Combined inflammatory indices amplify risk

## Model Calibration

### Calibration Performance

- **LightGBM**: Well-calibrated across probability ranges 0.05-0.30
- **XGBoost**: Slight overestimation at high-risk range (>0.40)
- **Logistic Regression**: Excellent calibration (inherent property)

### Decision Curve Analysis

**Net Benefit Analysis:**
- Positive net benefit over treat-all strategy: threshold 0.05-0.30
- Positive net benefit over treat-none strategy: threshold 0.02-0.50
- Maximum net benefit at threshold: 0.10 (10% predicted risk)

**Clinical Interpretation:**
- Model useful for risk stratification in clinical decision-making
- Optimal threshold depends on intervention cost-benefit ratio
- Recommended threshold: 0.10 for ICU admission decisions

## Subgroup Performance

### Performance Across Demographics

| Subgroup | N | AUROC (95% CI) | AUPRC |
|----------|---|----------------|-------|
| Age <65 | 12,847 | 0.893 (0.875-0.911) | 0.298 |
| Age ≥65 | 7,682 | 0.933 (0.919-0.947) | 0.412 |
| Male | 11,234 | 0.918 (0.903-0.933) | 0.361 |
| Female | 9,295 | 0.909 (0.891-0.927) | 0.338 |
| 2022-2023 | 10,156 | 0.911 (0.894-0.928) | 0.345 |
| 2024-2025 | 10,373 | 0.917 (0.901-0.933) | 0.355 |

**Findings:**
- Robust performance across all subgroups
- Slightly better performance in elderly patients (higher baseline risk)
- No significant sex-based differences
- Stable performance across admission years

## Model Limitations

1. **Single-center data**: External validation needed
2. **Retrospective design**: Potential selection bias
3. **Missing data**: Median imputation may introduce bias
4. **Class imbalance**: SMOTE may generate unrealistic synthetic samples
5. **Temporal validation**: Not tested on prospective cohorts
6. **Generalizability**: Limited to tertiary care setting in Shanghai

## Future Directions

1. **External validation**: Multi-center cohorts
2. **Prospective validation**: Real-time clinical implementation
3. **Model updating**: Continuous learning with new data
4. **Feature expansion**: Include clinical scores (SOFA, APACHE II)
5. **Explainability**: Enhanced SHAP visualizations for clinicians
