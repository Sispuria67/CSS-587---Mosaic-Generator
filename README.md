LEAN PCOS CLASSIFICATION AND SENSITIVITY ANALYSIS
==================================================

1. PROJECT OVERVIEW
-------------------

This project investigates whether machine learning models have different abilities to identify PCOS-positive patients across lower-BMI and higher-BMI subgroups.

The primary research question is:

Do PCOS classification models have lower sensitivity for patients with lower BMI, and does removing BMI-related or body-size features affect the sensitivity difference between BMI subgroups?

Two machine learning classifiers are evaluated:

- Random Forest
- Logistic Regression

Each classifier is evaluated using three feature configurations:

1. All features: Uses all 41 available features.
2. Without BMI: Removes the BMI feature, leaving 40 features.
3. Without body features: Removes six body-size measurements, leaving 35 features.

The project compares model performance using overall accuracy, sensitivity, false negative rate (FNR), specificity, precision, ROC-AUC, and average precision.


2. DATASET
----------

Dataset name: PCOS_data.csv
Source: Kaggle, uploaded by Prasoon Kottarathil.

The dataset contains 541 patient records and clinical, demographic, and symptom-related features. The target variable is PCOS (Y/N).

BMI SUBGROUP DEFINITIONS

Patients are separated into two groups using a BMI threshold of 25:

- Lower BMI: BMI below 25.
- Higher BMI: BMI greater than or equal to 25.

Dataset subgroup distribution:

Lower BMI (<25):
- Total patients: 311
- PCOS-positive patients: 83

Higher BMI (>=25):
- Total patients: 230
- PCOS-positive patients: 94

Total:
- Total patients: 541
- PCOS-positive patients: 177

Note: These are analytical BMI subgroups. A BMI below 25 does not independently establish a clinical diagnosis of Lean PCOS.

REMOVED BODY-SIZE FEATURES

The following six features are removed in the without-body-features configuration:

- Weight (Kg)
- Height(Cm)
- BMI
- Hip(inch)
- Waist(inch)
- Waist:Hip Ratio


3. TECHNOLOGIES AND REQUIREMENTS
--------------------------------

The project is implemented in Python.

SOFTWARE REQUIREMENTS

- Python 3.11.18
- Anaconda or Miniconda (recommended for environment management)
- An IDE or code editor, such as PyCharm or Visual Studio Code
- Terminal or command prompt

PYTHON LIBRARIES

The project uses the following libraries:

- NumPy: Numerical operations and array processing.
- Pandas: Dataset loading and data manipulation.
- Matplotlib: Generating graphs and visualizations.
- Scikit-learn: Machine learning, preprocessing, cross-validation, and evaluation.
- SciPy: Scientific and statistical operations.
- SHAP: Model explainability and feature contribution analysis.
- OS: File and directory management (included with Python).

TESTED PACKAGE VERSIONS

The following versions were used in the tested Python environment:

- NumPy 2.2.6
- Pandas 2.2.3
- Scikit-learn 1.9.1
- SciPy 1.17.1
- SHAP 0.51.0
- Matplotlib 3.11.2


4. PROJECT STRUCTURE
--------------------

Organize the project files as follows:

Lean-PCOS-Project/
|
|-- main.py
|-- PCOS_data.csv
|-- README.txt
|
|-- Final Results/
    |
    |-- overall_and_subgroup_results.csv
    |-- fold_level_results.csv
    |-- random_forest_feature_importance.csv
    |-- subgroup_uncertainty_results.csv
    |-- pcos_sensitivity_graph.png
    |-- pcos_fnr_graph.png
    |-- model_accuracy_graph.png
    |-- SHAP_all-features.png
    |-- SHAP_without-body-features.png
    |-- Feature_Importance_allfeatures.png
    |-- Feature_Importance_withoutBMI.png
    |-- Feature_Importance_withoutbodyfeatures.png

The main.py file contains the preprocessing, model construction, cross-validation, evaluation, feature importance, SHAP analysis, and visualization functions.

The PCOS_data