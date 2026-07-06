# Data Dictionary

## Patient Demographics

| Variable | Type | Description | Unit | Range |
|----------|------|-------------|------|-------|
| age | Numeric | Patient age at admission | years | 18-100 |
| sex | Categorical | Patient sex | - | Male/Female |
| admission_year | Categorical | Year of hospital admission | - | 2022-2025 |

## Inflammatory Markers

| Variable | Type | Description | Unit | Normal Range |
|----------|------|-------------|------|--------------|
| crp | Numeric | C-reactive protein | mg/L | 0-10 |
| pct | Numeric | Procalcitonin | ng/mL | 0-0.5 |
| wbc | Numeric | White blood cell count | ×10⁹/L | 4-10 |
| neutrophil_count | Numeric | Absolute neutrophil count | ×10⁹/L | 2-7 |
| lymphocyte_count | Numeric | Absolute lymphocyte count | ×10⁹/L | 1-4 |
| monocyte_count | Numeric | Absolute monocyte count | ×10⁹/L | 0.2-0.8 |
| platelet_count | Numeric | Platelet count | ×10⁹/L | 150-400 |

## Composite Inflammatory Indices

| Variable | Type | Description | Formula | Clinical Significance |
|----------|------|-------------|---------|----------------------|
| nlr | Numeric | Neutrophil-to-Lymphocyte Ratio | Neutrophils / Lymphocytes | Systemic inflammation marker |
| sii | Numeric | Systemic Immune-Inflammation Index | (Platelets × Neutrophils) / Lymphocytes | Immune-inflammatory status |
| siri | Numeric | Systemic Inflammatory Response Index | (Neutrophils × Monocytes) / Lymphocytes | Inflammatory response intensity |
| crp_albumin_ratio | Numeric | CRP/Albumin Ratio | CRP / Albumin | Nutritional-inflammatory status |

## Organ Function Markers

| Variable | Type | Description | Unit | Normal Range |
|----------|------|-------------|------|--------------|
| bun | Numeric | Blood urea nitrogen | mmol/L | 2.9-8.2 |
| creatinine | Numeric | Serum creatinine | μmol/L | 44-133 |
| albumin | Numeric | Serum albumin | g/L | 35-55 |
| total_bilirubin | Numeric | Total bilirubin | μmol/L | 5-21 |
| alt | Numeric | Alanine aminotransferase | U/L | 7-40 |
| ast | Numeric | Aspartate aminotransferase | U/L | 13-35 |

## Vital Signs

| Variable | Type | Description | Unit | Normal Range |
|----------|------|-------------|------|--------------|
| temperature | Numeric | Body temperature | °C | 36.5-37.5 |
| heart_rate | Numeric | Heart rate | bpm | 60-100 |
| respiratory_rate | Numeric | Respiratory rate | breaths/min | 12-20 |
| systolic_bp | Numeric | Systolic blood pressure | mmHg | 90-140 |
| diastolic_bp | Numeric | Diastolic blood pressure | mmHg | 60-90 |

## Outcome Variable

| Variable | Type | Description | Values |
|----------|------|-------------|--------|
| mortality | Binary | In-hospital mortality | 0 = Survived, 1 = Died |

## Missing Data Handling

- Missing values were imputed using median imputation for continuous variables
- Variables with >30% missing data were excluded from analysis
- Complete case analysis was performed for sensitivity analysis

## Data Collection

- All laboratory values represent the first measurement within 24 hours of admission
- Vital signs represent the worst value within the first 24 hours
- Data extracted from electronic health records (EHR) system
