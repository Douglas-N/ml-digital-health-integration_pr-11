# Machine Learning for Digital Oncology Care Integration

*An exploratory risk classification prototype for decentralised healthcare settings.*

## Project Overview

This project investigates the methodological and technological requirements for integrating machine learning into decentralised oncology care workflows, with particular attention to resource-constrained healthcare environments.

It explores how structured symptom reporting, treatment adherence indicators and clinical follow-up information could support risk stratification and referral prioritisation.

The prototype combines biomedical domain knowledge, supervised machine learning and cloud architecture design.

## Project Status

This is an exploratory computational prototype based on synthetic healthcare data representing a hypothetical decentralised care setting in Senegal.

It does not use verified patient-level clinical records and has not undergone clinical validation. No integration with operational healthcare platforms or clinical decision-support systems has been demonstrated.

## 1. Research Motivation

Decentralised oncology care presents several interconnected challenges:

- Limited access to specialist healthcare services.
- Long distances between patients and central hospitals.
- Fragmented clinical reporting.
- Delays in recognising patient deterioration.
- Difficulties in coordinating referrals and longitudinal follow-up.

These challenges motivate the investigation of computational methods for structured data analysis, risk classification and healthcare workflow coordination.

The broader research context includes digital health approaches relevant to med.ai and oncology-related initiatives such as p53-react. References to these initiatives provide research context and do not imply formal institutional endorsement, access to proprietary clinical data or completed technological integration.

## 2. Data and Feature Representation

The prototype uses synthetic tabular datasets designed to represent potentially relevant healthcare indicators.

The proposed analytical features include:

| Feature | Analytical relevance |
|---|---|
| Symptom severity | Patient-reported clinical condition |
| Days since last clinical visit | Continuity of clinical monitoring |
| Treatment adherence | Treatment follow-up |
| Side-effect severity | Treatment tolerability |
| Digital reporting activity | Engagement with remote monitoring |

The classification target is represented as a binary variable:

- 0 — Lower simulated risk
- 1 — Higher simulated risk

These labels represent synthetic classification targets rather than independently established clinical outcomes.

### Data Characterisation

| Category | Description |
|---|---|
| Data format | CSV |
| Data structure | Structured tabular data |
| Data model | Flat feature-target representation |
| Predictor types | Numerical, ordinal and potentially binary variables |
| Target type | Binary integer |
| Data origin | Synthetic |
| Analytical framework | Supervised binary classification |

A relational data model integrating patients, clinical visits, symptoms, treatments and outcomes could be considered in a future implementation.

## 3. Machine Learning Methodology

The prototype is structured around a Random Forest Classifier implemented using scikit-learn.

Random Forest was selected as an exploratory modelling approach because it:

- Captures nonlinear relationships between predictor variables.
- Can represent interactions between features without explicitly defining them.
- Reduces the variance associated with individual decision trees through ensemble averaging.
- Supports feature importance analysis.
- Provides a practical starting point for structured tabular classification problems.

The analytical workflow comprises:

1. Data ingestion and preprocessing.
2. Definition of predictor and target variables.
3. Model training.
4. Predictive performance assessment.
5. Feature importance analysis.
6. Illustrative inference on sample observations.

## 4. Model Evaluation

The evaluation framework considers:

- Precision.
- Recall.
- F1-score.
- Confusion matrix.

In a potential clinical risk-classification application, particular attention would be required to the consequences of false-negative and false-positive predictions.

Recall for the higher-risk class would be relevant when investigating the ability to identify potentially vulnerable patients. Precision would help evaluate the burden associated with unnecessary alerts.

Performance on synthetic data can demonstrate computational behaviour but cannot establish clinical predictive validity or generalisability.

Feature importance should likewise be interpreted as model-dependent statistical information rather than evidence of clinical causality.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Computational implementation |
| Pandas | Tabular data processing |
| scikit-learn | Machine learning and model evaluation |
| Matplotlib | Analytical visualisation |
| CSV | Structured data exchange |
| Git and GitHub | Version control and documentation |
| AWS | Proposed cloud integration architecture |

The project prioritises accessible analytical methods and a lightweight computational workflow before considering more complex modelling or deployment requirements.

## 6. Repository Structure

    .
    ├── README.md
    ├── main.py
    ├── requirements.txt
    ├── synthetic_medai_senegal.csv
    ├── synthetic_medic_senegal.csv
    └── LICENSE

## 7. Running the Prototype

Create an isolated Python environment and install the dependencies:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

Execute the analytical script:

    python main.py

The intended outputs include classification metrics, feature importance visualisation and illustrative predictions.

## 8. Proposed Cloud Architecture

A potential AWS-based architecture was considered for future integration with digital healthcare workflows.

    Digital Health Platform
            |
            v
    Amazon S3 — Data Storage
            |
            v
    Data Processing and Validation
            |
            v
    Machine Learning Inference
            |
            v
    API Gateway — Application Integration
            |
            v
    Clinician-facing Interface

Potential inference services include AWS Lambda or Amazon SageMaker, depending on model size, latency requirements and operational constraints.

This architecture remains conceptual and has not been deployed or validated in a production environment.

Any future healthcare implementation would require appropriate privacy controls, authentication, encryption, access management, audit logging and compliance assessment.

## 9. Methodological Limitations

- Synthetic data cannot adequately reproduce the complexity of real clinical populations.
- Simulated target labels may encode artificial relationships between predictors and outcomes.
- Model performance may therefore overestimate performance on independent clinical data.
- Feature importance does not establish causal relationships.
- Predicted class probabilities would require calibration before interpretation as clinical risk.
- External validation, subgroup assessment and uncertainty analysis remain necessary.
- Clinical usefulness and patient safety have not been established.

The prototype is intended for research and technical exploration, not medical decision-making.

## 10. Future Research Directions

- Integration with appropriately authorised and documented clinical datasets.
- Longitudinal analysis of symptom trajectories.
- Comparison with logistic regression and other interpretable baseline models.
- Probability calibration and uncertainty quantification.
- Survival analysis using Cox proportional hazards and parametric survival models.
- Model explainability using SHAP and permutation importance.
- External validation and subgroup performance assessment.
- Reproducible cloud-based training and inference workflows.
- Model monitoring, data drift assessment and retraining strategies.

## Development and Analytical Approach

The project draws on my background in biochemistry, biomedical research, quantitative data analysis and cloud engineering.

Its methodological focus is the translation of biomedical research questions into structured computational problems, the evaluation of appropriate analytical methods and the investigation of potential technological integration pathways.

Particular attention is given to the distinction between computational feasibility, statistical model performance and clinically validated evidence.

___

## Critical Assessment of Model Complexity

Inspection of the synthetic dataset suggests that the classification target follows a deterministic symptom-severity threshold. This introduces circularity between the predictor variables and the simulated outcome.

To investigate whether ensemble learning is justified, the analytical workflow compares a Random Forest classifier with a single-split decision tree.

This comparison illustrates the importance of baseline selection, model parsimony and critical assessment of target construction.

High classification performance on this dataset should therefore be interpreted as the ability to reproduce a synthetic decision rule rather than evidence of clinical predictive validity.


## Author

**Douglas Norberto, PhD**

Biomedical Research | Applied Data Analytics | Machine Learning | Cloud Engineering

Berlin, Germany

## License

MIT License.
