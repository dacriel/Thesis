# Eenheid 50

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** Gradient-boosted trees versus neural networks on small tabular datasets

**Hypothese:** On small tabular datasets, CatBoost achieves a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs).

**Onderzoeksvraag:** Does CatBoost achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Verify that datasets of small tabular data (with characteristics such as <10000 samples and <50 features) are readily available on commonly used platforms like UCI Machine Learning Repository or OpenML; if not found, fallback to generating small synthetic datasets using scikit-learn's dataset generation utilities for controlled comparison.
2. 2. Load a chosen real-world tabular dataset that complies with the small dataset criteria (<10000 samples and <50 features). Split it into training (70%), validation (15%), and test (15%) sets, with stratification based on class labels if applicable.
3. 3. Configure and train a CatBoost model on the training set using 5-fold cross-validation to select hyperparameters, focusing on logloss as the evaluation metric, and apply early stopping on the validation set. Log the best validation logloss achieved in each fold.
4. 4. Configure and train a Multilayer Perceptron (MLP) using PyTorch, with 1-2 hidden layers suitable for the data dimensions. Use grid search over a range of hyperparameters (e.g., learning rate, batch size, number of neurons in hidden layers) with 5-fold cross-validation focusing on minimizing logloss. Apply early stopping based on validation set logloss.
5. 5. Ensure both models are trained to converge; verify that logloss significantly decreases on the training sets compared to trivial guessing (baseline performance).
6. 6. Evaluate both models on the test set, recording the logloss and variance across multiple random seeds (e.g., 5 different seeds to ensure statistical reliability).
7. 7. Conduct statistical tests (e.g., paired t-test) to compare the test logloss between CatBoost and MLP across different seeds, applying Bonferroni correction for multiple comparisons if necessary.
8. 8. Report the mean logloss values with standard deviation and determine the statistical significance of the results within a 95% confidence interval.

**Verwachte output:** The expected outcome of the experiment includes mean and standard deviation of logloss for both CatBoost and MLP approaches on the test set, along with statistical significance verdict confirming or refuting the hypothesis.

**Dataset (motivatie):** To accurately evaluate the performance of CatBoost and MLPs on small tabular datasets, it is necessary to use real-world tabular datasets to capture the nuanced relationships and variances that artificial datasets may not present.

## Convergentie (berekend uit output.json)

| Conditie | Max. epochs | Runs | Beste epoch in de laatste epochs | Vanaf epoch |
| --- | --- | --- | --- | --- |
| ionosphere/catboost | 2000 | 5 | 0 | 1801 |
| ionosphere/mlp | 300 | 5 | 0 | 261 |
| diabetes/catboost | 2000 | 5 | 0 | 1801 |
| diabetes/mlp | 300 | 5 | 0 | 261 |
| breast-w/catboost | 2000 | 5 | 0 | 1801 |
| breast-w/mlp | 300 | 5 | 0 | 261 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: OpenML datasets ionosphere, diabetes, breast-w", "experiment": {"topic": "Gradient-boosted trees versus neural networks on small tabular datasets", "research_question": "Does CatBoost achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets?", "seeds": ["... (5 van 5 items weggelaten; mean=2.0, min=0, max=4)"], "split": "train 70% / val 15% / test 15% (stratified)", "cv_folds": 5, "catboost_grid_size": 12, "mlp_grid_size": 12, "catboost_max_iterations": 2000, "catboost_patience": 80, "mlp_max_epochs": 300, "mlp_patience": 40}, "step1_dataset_verification": {"platform": "OpenML", "candidates_checked": {"ionosphere": {"available": true, "n_samples": 351, "n_features_after_encoding": 34, "n_classes": 2, "class_distribution": {"0": 126, "1": 225}, "meets_small_criteria": true}, "diabetes": {"available": true, "n_samples": 768, "n_features_after_encoding": 8, "n_classes": 2, "class_distribution": {"0": 500, "1": 268}, "meets_small_criteria": true}, "breast-w": {"available": true, "n_samples": 699, "n_features_after_encoding": 9, "n_classes": 2, "class_distribution": {"0": 458, "1": 241}, "meets_small_criteria": true}, "credit-g": {"available": true, "n_samples": 1000, "n_features_after_encoding": 61, "n_classes": 2, "class_distribution": {"0": 300, "1": 700}, "meets_small_criteria": false}, "tic-tac-toe": {"available": true, "n_samples": 958, "n_features_after_encoding": 27, "n_classes": 2, "class_distribution": {"0": 332, "1": 626}, "meets_small_criteria": true}}, "selected_datasets": ["... (3 van 3 items weggelaten)"], "criteria": {"max_samples": 10000, "max_features": 50}}, "datasets": {"ionosphere": {"shape": {"n_samples": 351, "n_features": 34}, "class_distribution": {"0": 126, "1": 225}, "split_sizes": {"train": 245, "val": 53, "test": 53}, "baseline_logloss": {"train_prior": 0.653, "val_prior": 0.653, "test_prior": 0.653}, "cv_logs": {"catboost": {"0": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.177, min=0.059, max=0.321)"], "selected_cv_mean_logloss": 0.177}, "1": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 3}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.153, min=0.069, max=0.25)"], "selected_cv_mean_logloss": 0.153}, "2": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.191, min=0.087, max=0.283)"], "selected_cv_mean_logloss": 0.191}, "3": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.181, min=0.086, max=0.347)"], "selected_cv_mean_logloss": 0.181}, "4": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.167, min=0.09, max=0.243)"], "selected_cv_mean_logloss": 0.167}}, "mlp": {"0": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [32], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.152, min=0.023, max=0.323)"], "selected_cv_mean_logloss": 0.152}, "1": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.13, min=0.034, max=0.216)"], "selected_cv_mean_logloss": 0.13}, "2": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.159, min=0.11, max=0.213)"], "selected_cv_mean_logloss": 0.159}, "3": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [32], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.219, min=0.055, max=0.531)"], "selected_cv_mean_logloss": 0.219}, "4": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.15, min=0.088, max=0.205)"], "selected_cv_mean_logloss": 0.15}}}, "per_seed_test_logloss": {"catboost": {"0": 0.144, "1": 0.159, "2": 0.173, "3": 0.162, "4": 0.202}, "mlp": {"0": 0.206, "1": 0.15, "2": 0.156, "3": 0.222, "4": 0.184}}, "per_seed_train_logloss": {"catboost": {"0": 0.04, "1": 0.033, "2": 0.051, "3": 0.048, "4": 0.093}, "mlp": {"0": 0.159, "1": 0.11, "2": 0.116, "3": 0.167, "4": 0.152}}, "selected_hyperparameters": {"catboost": {"0": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "1": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 3}, "2": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "3": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "4": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}}, "mlp": {"0": {"hidden": [32], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "1": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "2": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "3": {"hidden": [32], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "4": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 32, "dropout": 0.0}}}, "summary": {"catboost_mean_logloss": 0.168, "catboost_std_logloss": 0.022, "mlp_mean_logloss": 0.183, "mlp_std_logloss": 0.031, "mean_difference_mlp_minus_catboost": 0.016, "difference_95ci": ["... (2 van 2 items weggelaten; mean=0.016, min=-0.036, max=0.067)"], "paired_t_statistic": 0.833, "paired_t_p_value_raw": 0.452, "catboost_better_on_mean": true}}, "diabetes": {"shape": {"n_samples": 768, "n_features": 8}, "class_distribution": {"0": 500, "1": 268}, "split_sizes": {"train": 536, "val": 116, "test": 116}, "baseline_logloss": {"train_prior": 0.647, "val_prior": 0.65, "test_prior": 0.644}, "cv_logs": {"catboost": {"0": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.465, min=0.409, max=0.49)"], "selected_cv_mean_logloss": 0.465}, "1": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 3}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.465, min=0.427, max=0.514)"], "selected_cv_mean_logloss": 0.465}, "2": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 3}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.463, min=0.419, max=0.484)"], "selected_cv_mean_logloss": 0.463}, "3": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.463, min=0.418, max=0.504)"], "selected_cv_mean_logloss": 0.463}, "4": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 3}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.453, min=0.38, max=0.528)"], "selected_cv_mean_logloss": 0.453}}, "mlp": {"0": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [64], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.477, min=0.4, max=0.515)"], "selected_cv_mean_logloss": 0.477}, "1": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [32], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.472, min=0.416, max=0.509)"], "selected_cv_mean_logloss": 0.472}, "2": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [32], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.47, min=0.41, max=0.5)"], "selected_cv_mean_logloss": 0.47}, "3": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [64], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.472, min=0.446, max=0.502)"], "selected_cv_mean_logloss": 0.472}, "4": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.474, min=0.415, max=0.577)"], "selected_cv_mean_logloss": 0.474}}}, "per_seed_test_logloss": {"catboost": {"0": 0.467, "1": 0.471, "2": 0.484, "3": 0.476, "4": 0.466}, "mlp": {"0": 0.456, "1": 0.451, "2": 0.459, "3": 0.45, "4": 0.469}}, "per_seed_train_logloss": {"catboost": {"0": 0.386, "1": 0.397, "2": 0.423, "3": 0.414, "4": 0.412}, "mlp": {"0": 0.449, "1": 0.443, "2": 0.448, "3": 0.453, "4": 0.421}}, "selected_hyperparameters": {"catboost": {"0": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "1": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 3}, "2": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 3}, "3": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "4": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 3}}, "mlp": {"0": {"hidden": [64], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "1": {"hidden": [32], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "2": {"hidden": [32], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "3": {"hidden": [64], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "4": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 16, "dropout": 0.0}}}, "summary": {"catboost_mean_logloss": 0.473, "catboost_std_logloss": 0.007, "mlp_mean_logloss": 0.457, "mlp_std_logloss": 0.008, "mean_difference_mlp_minus_catboost": -0.016, "difference_95ci": ["... (2 van 2 items weggelaten; mean=-0.016, min=-0.031, max=-0.001)"], "paired_t_statistic": -2.942, "paired_t_p_value_raw": 0.042, "catboost_better_on_mean": false}}, "breast-w": {"shape": {"n_samples": 699, "n_features": 9}, "class_distribution": {"0": 458, "1": 241}, "split_sizes": {"train": 489, "val": 105, "test": 105}, "baseline_logloss": {"train_prior": 0.645, "val_prior": 0.643, "test_prior": 0.643}, "cv_logs": {"catboost": {"0": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 8, "learning_rate": 0.1, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.085, min=0.044, max=0.141)"], "selected_cv_mean_logloss": 0.085}, "1": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 6, "learning_rate": 0.03, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.088, min=0.062, max=0.111)"], "selected_cv_mean_logloss": 0.088}, "2": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 8, "learning_rate": 0.1, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten;  ... [afgekapt, 7061 tekens weggelaten]
```

## Stdout (laatste 3000 tekens)

```
loss=0.1645 best=0.1105
      [D=breast-w seed=4 fold=4] early stop at epoch 53 (patience=40)
    fold 4: best_val_logloss=0.1105, best_epoch=13
      [D=breast-w seed=4 fold=5] epoch=1 train_bce=0.4935 val_logloss=0.3227 best=0.3227
      [D=breast-w seed=4 fold=5] epoch=40 train_bce=0.0099 val_logloss=0.2453 best=0.1057
      [D=breast-w seed=4 fold=5] early stop at epoch 47 (patience=40)
    fold 5: best_val_logloss=0.1057, best_epoch=7
[Dataset breast-w] [Seed 4] Best MLP params={'hidden': (64,), 'lr': 0.003, 'batch_size': 16, 'dropout': 0.0}, cv_mean=0.0841
      [D=breast-w seed=4 final] epoch=1 train_bce=0.4213 val_logloss=0.1975 best=0.1975
      [D=breast-w seed=4 final] epoch=40 train_bce=0.0245 val_logloss=0.0668 best=0.0565
      [D=breast-w seed=4 final] early stop at epoch 64 (patience=40)
[Dataset breast-w] [Seed 4] done in 79.9s | Cat train/test=0.0356/0.0950 (best_iter=39) | MLP train/test=0.0462/0.0999 (best_epoch=24)

[Step 7/8] Statistical comparison and significance summary...
Plot saved to /app/plot.png

Experiment completed successfully.
{
  "n_datasets": 3,
  "datasets_evaluated": [
    "ionosphere",
    "diabetes",
    "breast-w"
  ],
  "per_dataset": {
    "ionosphere": {
      "catboost_mean_logloss": 0.167978615325075,
      "catboost_std_logloss": 0.021597222140922665,
      "mlp_mean_logloss": 0.18348996043205262,
      "mlp_std_logloss": 0.03097053764951826,
      "mean_difference_mlp_minus_catboost": 0.015511345106977631,
      "difference_95ci": [
        -0.03620423543653043,
        0.06722692565048569
      ],
      "paired_t_statistic": 0.8327548051224183,
      "paired_t_p_value_raw": 0.4518156684045379,
      "catboost_better_on_mean": true
    },
    "diabetes": {
      "catboost_mean_logloss": 0.4726819366152622,
      "catboost_std_logloss": 0.007367472650769767,
      "mlp_mean_logloss": 0.45669944286346437,
      "mlp_std_logloss": 0.0075356394062812675,
      "mean_difference_mlp_minus_catboost": -0.015982493751797867,
      "difference_95ci": [
        -0.03106675506329326,
        -0.0008982324403024721
      ],
      "paired_t_statistic": -2.9417759099821894,
      "paired_t_p_value_raw": 0.04231422817157445,
      "catboost_better_on_mean": false
    },
    "breast-w": {
      "catboost_mean_logloss": 0.12162951756544911,
      "catboost_std_logloss": 0.02083413115468837,
      "mlp_mean_logloss": 0.10426766872406006,
      "mlp_std_logloss": 0.008818530574890574,
      "mean_difference_mlp_minus_catboost": -0.017361848841389027,
      "difference_95ci": [
        -0.04365022470699122,
        0.008926527024213166
      ],
      "paired_t_statistic": -1.8336705348135554,
      "paired_t_p_value_raw": 0.1406272283293882,
      "catboost_better_on_mean": false
    }
  },
  "mean_of_dataset_means_catboost": 0.2540966898352621,
  "mean_of_dataset_means_mlp": 0.248152357339859,
  "catboost_better_on_majority_of_datasets": false,
  "hypothesis_supported": false,
  "hypothesis_verdict": "not_supported"
}

```

## Code

```python
import json
import os
import time
import traceback
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

from sklearn.datasets import fetch_openml, make_classification
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.metrics import log_loss

from catboost import CatBoostClassifier

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

# ----------------------- Global config -----------------------
torch.set_num_threads(2)
np.random.seed(0)

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"

SEEDS = [0, 1, 2, 3, 4]
N_SPLITS_CV = 5

DATASET_CANDIDATES = [
    "ionosphere",
    "diabetes",
    "breast-w",
    "credit-g",  # fallback candidate
    "tic-tac-toe",  # fallback candidate
]
TARGET_DATASETS = ["ionosphere", "diabetes", "breast-w"]

CAT_GRID = [
    {"depth": d, "learning_rate": lr, "l2_leaf_reg": l2}
    for d in [4, 6, 8]
    for lr in [0.03, 0.1]
    for l2 in [1, 3]
]
CAT_MAX_ITERS = 2000
CAT_PATIENCE = 80

MLP_GRID = [
    {"hidden": h, "lr": lr, "batch_size": bs, "dropout": dr}
    for h in [(32,), (64,), (64, 32)]
    for lr in [1e-3, 3e-3]
    for bs in [16, 32]
    for dr in [0.0]
]
MLP_MAX_EPOCHS = 300
MLP_PATIENCE = 40


# ----------------------- Utility -----------------------
def safe_float(x):
    return float(x) if x is not None else None


def write_json(payload):
    with open(OUTPUT_PATH, "w") as f:
        json.dump(payload, f, indent=2)


def sigmoid_np(x):
    return 1.0 / (1.0 + np.exp(-x))


def convergence_tail_window(max_epochs, patience):
    return max(patience, int(np.ceil(0.1 * max_epochs)), 2)


def convergence_check(best_epochs, max_epochs, patience):
    if len(best_epochs) == 0:
        return {
            "passes": False,
            "reason": "no epochs recorded",
            "tail_window": convergence_tail_window(max_epochs, patience),
            "fraction_in_tail": None,
        }
    tail = convergence_tail_window(max_epochs, patience)
    threshold = max_epochs - tail + 1
    in_tail = sum(1 for e in best_epochs if e >= threshold)
    frac = in_tail / len(best_epochs)
    return {
        "passes": bool(frac <= 0.30),
        "tail_window": int(tail),
        "tail_start_epoch": int(threshold),
        "fraction_in_tail": float(frac),
        "count_in_tail": int(in_tail),
        "n_runs": int(len(best_epochs)),
    }


# ----------------------- MLP -----------------------
class MLPBinary(nn.Module):
    def __init__(self, input_dim, hidden=(64,), dropout=0.0):
        super().__init__()
        layers = []
        prev = input_dim
        for h in hidden:
            layers += [nn.Linear(prev, h), nn.ReLU()]
            if dropout > 0:
                layers.append(nn.Dropout(dropout))
            prev = h
        layers.append(nn.Linear(prev, 1))
        self.net = nn.Sequential(*layers)

    def forward(self, x):
        return self.net(x).squeeze(1)


def train_mlp_once(X_tr, y_tr, X_va, y_va, params, seed, max_epochs, patience, verbose_prefix=""):
    torch.manual_seed(seed)
    np.random.seed(seed)

    scaler = StandardScaler()
    X_tr_s = scaler.fit_transform(X_tr)
    X_va_s = scaler.transform(X_va)

    Xtr_t = torch.tensor(X_tr_s, dtype=torch.float32)
    ytr_t = torch.tensor(y_tr, dtype=torch.float32)
    Xva_t = torch.tensor(X_va_s, dtype=torch.float32)

    ds = TensorDataset(Xtr_t, ytr_t)
    dl = DataLoader(ds, batch_size=params["batch_size"], shuffle=True)

    model = MLPBinary(input_dim=X_tr.shape[1], hidden=params["hidden"], dropout=params["dropout"])
    opt = torch.optim.Adam(model.parameters(), lr=params["lr"])
    crit = nn.BCEWithLogitsLoss()

    best_val = float("inf")
    best_state = None
    best_epoch = 1
    bad_epochs = 0

    train_losses = []
    val_losses = []

    for epoch in range(1, max_epochs + 1):
        model.train()
        running = 0.0
        n_batches = 0
        for xb, yb in dl:
            opt.zero_grad()
            logits = model(xb)
            loss = crit(logits, yb)
            loss.backward()
            opt.step()
            running += loss.item()
            n_batches += 1

        mean_train_loss = running / max(n_batches, 1)
        train_losses.append(float(mean_train_loss))

        model.eval()
        with torch.no_grad():
            val_logits = model(Xva_t).cpu().numpy()
            val_probs = sigmoid_np(val_logits)
        val_ll = log_loss(y_va, val_probs, labels=[0, 1])
        val_losses.append(float(val_ll))

        if val_ll < best_val - 1e-6:
            best_val = float(val_ll)
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            best_epoch = int(epoch)
            bad_epochs = 0
        else:
            bad_epochs += 1

        if epoch == 1 or epoch % 40 == 0:
            print(f"{verbose_prefix} epoch={epoch} train_bce={mean_train_loss:.4f} val_logloss={val_ll:.4f} best={best_val:.4f}")

        if bad_epochs >= patience:
            print(f"{verbose_prefix} early stop at epoch {epoch} (patience={patience})")
            break

    if best_state is not None:
        model.load_state_dict(best_state)

    model.eval()
    with torch.no_grad():
        tr_logits = model(Xtr_t).cpu().numpy()
        va_logits = model(Xva_t).cpu().numpy()
    tr_probs = sigmoid_np(tr_logits)
    va_probs = sigmoid_np(va_logits)

    out = {
        "model": model,
        "scaler": scaler,
        "best_val_logloss": float(best_val),
        "best_epoch": int(best_epoch),
        "train_logloss": float(log_loss(y_tr, tr_probs, labels=[0, 1])),
        "val_logloss": float(log_loss(y_va, va_probs, labels=[0, 1])),
        "train_losses": train_losses,
        "val_losses": val_losses,
    }
    return out


def predict_mlp(model, scaler, X):
    Xs = scaler.transform(X)
    Xt = torch.tensor(Xs, dtype=torch.float32)
    model.eval()
    with torch.no_grad():
        logits = model(Xt).cpu().numpy()
    probs = sigmoid_np(logits)
    return probs


# ----------------------- Data loading -----------------------
def load_openml_dataset(name):
    X_df, y_ser = fetch_openml(name=name, version=1, as_frame=True, parser="auto", return_X_y=True)
    # one-hot encode categoricals if needed
    X_df = pd.get_dummies(X_df, drop_first=False)
    imputer = SimpleImputer(strategy="median")
    X = imputer.fit_transform(X_df).astype(np.float32)
    y = LabelEncoder().fit_transform(y_ser.astype(str).to_numpy())
    return X, y, X_df


# ----------------------- Plot -----------------------
def make_plot(results, warnings_list):
    try:
        datasets = [d for d in results.get("datasets", {}).keys() if "per_seed_test_logloss" in results["datasets"][d]]
        if len(datasets) == 0:
            warnings_list.append("Plot skipped: no dataset results available.")
            return

        fig, ax = plt.subplots(figsize=(10, 5))
        positions = []
        data = []
        colors = []
        tick_positions = []
        tick_labels = []

        x = 1
        for d in datasets:
            dres = results["datasets"][d]
            cat_vals = [float(v) for _, v in sorted(dres["per_seed_test_logloss"]["catboost"].items(), key=lambda kv: int(kv[0]))]
            mlp_vals = [float(v) for _, v in sorted(dres["per_seed_test_logloss"]["mlp"].items(), key=lambda kv: int(kv[0]))]
            data.extend([cat_vals, mlp_vals])
            positions.extend([x, x + 0.8])
            colors.extend(["#4C72B0", "#DD8452"])
            tick_positions.append(x + 0.4)
            tick_labels.append(d)
            x += 2.2

        bp = ax.boxplot(data, positions=positions, widths=0.6, patch_artist=True, showmeans=True)
        for patch, c in zip(bp["boxes"], colors):
            patch.set_facecolor(c)
            patch.set_alpha(0.6)

        for i, vals in enumerate(data):
            jitter = np.linspace(-0.08, 0.08, len(vals))
            ax.scatter(np.full(len(vals), positions[i]) + jitter, vals, s=18, color="black", alpha=0.75)

        ax.set_xticks(tick_positions)
        ax.set_xticklabels(tick_labels, rotation=15)
        ax.set_ylabel("Test Logloss (lower is better)")
        ax.set_title("CatBoost vs MLP across small OpenML tabular datasets")
        ax.grid(True, axis="y", alpha=0.3)

        from matplotlib.patches import Patch
        ax.legend(handles=[Patch(facecolor="#4C72B0", alpha=0.6, label="CatBoost"), Patch(facecolor="#DD8452", alpha=0.6, label="MLP")], loc="best")

        fig.tight_layout()
        fig.savefig(PLOT_PATH, dpi=150)
        plt.close(fig)
        print(f"Plot saved to {PLOT_PATH}")
    except Exception as e:
        warnings_list.append(f"Plot generation failed: {repr(e)}")
        print(f"WARNING: plot failed: {e}")


# ----------------------- Main -----------------------
def main():
    t0 = time.time()

    result = {
        "dataset_used": None,
        "experiment": {
            "topic": "Gradient-boosted trees versus neural networks on small tabular datasets",
            "research_question": "Does CatBoost achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets?",
            "seeds": SEEDS,
            "split": "train 70% / val 15% / test 15% (stratified)",
            "cv_folds": N_SPLITS_CV,
            "catboost_grid_size": len(CAT_GRID),
            "mlp_grid_size": len(MLP_GRID),
            "catboost_max_iterations": CAT_MAX_ITERS,
            "catboost_patience": CAT_PATIENCE,
            "mlp_max_epochs": MLP_MAX_EPOCHS,
            "mlp_patience": MLP_PATIENCE,
        },
        "step1_dataset_verification": {
            "platform": "OpenML",
            "candidates_checked": {},
            "selected_datasets": [],
            "criteria": {"max_samples": 10000, "max_features": 50},
        },
        "datasets": {},
        "summary": {},
        "statistical_test": {},
        "sanity_checks": [],
        "training_convergence": {},
        "deviations": [],
        "warnings": [],
    }
    write_json(result)

    # Step 1: verify availability
    print("[Step 1] Verifying small tabular datasets availability on OpenML...")
    availability = {}
    loaded_cache = {}

    for name in DATASET_CANDIDATES:
        try:
            X, y, X_df = load_openml_dataset(name)
            classes, counts = np.unique(y, return_counts=True)
            ok_small = bool((X.shape[0] < 10000) and (X.shape[1] < 50))
            availability[name] = {
                "available": True,
                "n_samples": int(X.shape[0]),
                "n_features_after_encoding": int(X.shape[1]),
                "n_classes": int(len(classes)),
                "class_distribution": {str(int(k)): int(v) for k, v in zip(classes, counts)},
                "meets_small_criteria": ok_small,
            }
            loaded_cache[name] = (X, y)
            print(f"  - {name}: available, shape={X.shape}, classes={len(classes)}, meets_small={ok_small}")
        except Exception as e:
            availability[name] = {"available": False, "error": repr(e)}
            print(f"  - {name}: unavailable ({repr(e)})")

    # select datasets
    selected = []
    for name in TARGET_DATASETS:
        if name in loaded_cache:
            X, y = loaded_cache[name]
            if X.shape[0] < 10000 and X.shape[1] < 50 and len(np.unique(y)) == 2:
                selected.append(name)

    if len(selected) < 2:
        # add fallback datasets from candidates that satisfy criteria
        for name, (X, y) in loaded_cache.items():
            if name in selected:
                continue
            if X.shape[0] < 10000 and X.shape[1] < 50 and len(np.unique(y)) == 2:
                selected.append(name)
            if len(selected) >= 2:
                break

    if len(selected) == 0:
        print("WARNING: No suitable real OpenML dataset available; using synthetic fallback.")
        result["warnings"].append("No suitable real OpenML dataset available; synthetic fallback used.")
        X_syn, y_syn = make_classification(
            n_samples=3000,
            n_features=20,
            n_informative=12,
            n_redundant=4,
            n_classes=2,
            class_sep=1.2,
            random_state=42,
        )
        loaded_cache["synthetic_fallback"] = (X_syn.astype(np.float32), y_syn.astype(int))
        selected = ["synthetic_fallback"]
        result["deviations"].append({
            "spec_step": "Step 2 (real-world dataset)",
            "done_instead": "Used synthetic fallback dataset",
            "reason": "No suitable OpenML datasets were reachable at runtime",
        })
        result["dataset_used"] = "synthetisch: sklearn.make_classification(n=3000, d=20) door ontbrekende OpenML-toegang"
    else:
        selected = selected[:3]
        result["dataset_used"] = "echt: OpenML datasets " + ", ".join(selected)

    result["step1_dataset_verification"]["candidates_checked"] = availability
    result["step1_dataset_verification"]["selected_datasets"] = selected
    write_json(result)

    # run benchmark per dataset
    for dataset_name in selected:
        print("\n" + "=" * 80)
        print(f"[Dataset] {dataset_name}")

        X, y = loaded_cache[dataset_name]
        X = np.asarray(X, dtype=np.float32)
        y = np.asarray(y, dtype=int)

        # Step 2 split
        X_train_val, X_test, y_train_val, y_test = train_test_split(
            X, y, test_size=0.15, random_state=42, stratify=y
        )
        val_ratio_of_trainval = 0.15 / 0.85
        X_train, X_val, y_train, y_val = train_test_split(
            X_train_val, y_train_val, test_size=val_ratio_of_trainval, random_state=42, stratify=y_train_val
        )
        print(f"Split sizes -> train={len(X_train)}, val={len(X_val)}, test={len(X_test)}")

        # baseline
        p1 = np.clip(np.mean(y_train), 1e-6, 1 - 1e-6)
        baseline_train = log_loss(y_train, np.full(len(y_train), p1), labels=[0, 1])
        baseline_val = log_loss(y_val, np.full(len(y_val), p1), labels=[0, 1])
        baseline_test = log_loss(y_test, np.full(len(y_test), p1), labels=[0, 1])
        print(f"Baseline prior logloss: train={baseline_train:.4f}, val={baseline_val:.4f}, test={baseline_test:.4f}")

        dres = {
            "shape": {"n_samples": int(X.shape[0]), "n_features": int(X.shape[1])},
            "class_distribution": {str(int(k)): int(v) for k, v in zip(*np.unique(y, return_counts=True))},
            "split_sizes": {"train": int(len(X_train)), "val": int(len(X_val)), "test": int(len(X_test))},
            "baseline_logloss": {
                "train_prior": float(baseline_train),
                "val_prior": float(baseline_val),
                "test_prior": float(baseline_test),
            },
            "cv_logs": {"catboost": {}, "mlp": {}},
            "per_seed_test_logloss": {"catboost": {}, "mlp": {}},
            "per_seed_train_logloss": {"catboost": {}, "mlp": {}},
            "selected_hyperparameters": {"catboost": {}, "mlp": {}},
        }

        cat_seed_test_losses = []
        mlp_seed_test_losses = []
        cat_seed_train_losses = []
        mlp_seed_train_losses = []
        cat_best_epochs = []
        mlp_best_epochs = []

        # Step 3 & 4 per seed
        for seed in SEEDS:
            seed_t0 = time.time()
            print("\n" + "-" * 70)
            print(f"[Dataset {dataset_name}] Seed {seed} start")

            skf = StratifiedKFold(n_splits=N_SPLITS_CV, shuffle=True, random_state=seed)

            # CatBoost CV
            best_cat_score = float("inf")
            best_cat_params = None
            best_cat_fold_losses = None
            cat_grid_records = []

            for gi, params in enumerate(CAT_GRID, start=1):
                fold_losses = []
                print(f"[Dataset {dataset_name}] [Seed {seed}] CatBoost grid {gi}/{len(CAT_GRID)} {params}")
                for fold_idx, (tr_idx, va_idx) in enumerate(skf.split(X_train, y_train), start=1):
                    Xtr_f, Xva_f = X_train[tr_idx], X_train[va_idx]
                    ytr_f, yva_f = y_train[tr_idx], y_train[va_idx]

                    model = CatBoostClassifier(
                        iterations=CAT_MAX_ITERS,
                        loss_function="Logloss",
                        eval_metric="Logloss",
                        depth=params["depth"],
                        learning_rate=params["learning_rate"],
                        l2_leaf_reg=params["l2_leaf_reg"],
                        random_seed=seed,
                        verbose=False,
                    )
                    model.fit(
                        Xtr_f,
                        ytr_f,
                        eval_set=(Xva_f, yva_f),
                        early_stopping_rounds=CAT_PATIENCE,
                        use_best_model=True,
                        verbose=False,
                    )
                    probs = model.predict_proba(Xva_f)[:, 1]
                    ll = log_loss(yva_f, probs, labels=[0, 1])
                    fold_losses.append(float(ll))
                    print(f"    fold {fold_idx}: val_logloss={ll:.4f}, best_iter={model.get_best_iteration()+1}")

                mean_ll = float(np.mean(fold_losses))
                cat_grid_records.append({
                    "params": params,
                    "fold_val_loglosses": fold_losses,
                    "mean_val_logloss": mean_ll,
                })
                if mean_ll < best_cat_score:
                    best_cat_score = mean_ll
                    best_cat_params = params
                    best_cat_fold_losses = fold_losses

            print(f"[Dataset {dataset_name}] [Seed {seed}] Best CatBoost params={best_cat_params}, cv_mean={best_cat_score:.4f}")

            # CatBoost final fit on train, early stop on val
            cat_final = CatBoostClassifier(
                iterations=CAT_MAX_ITERS,
                loss_function="Logloss",
                eval_metric="Logloss",
                depth=best_cat_params["depth"],
                learning_rate=best_cat_params["learning_rate"],
                l2_leaf_reg=best_cat_params["l2_leaf_reg"],
                random_seed=seed,
                verbose=False,
            )
            cat_final.fit(
                X_train,
                y_train,
                eval_set=(X_val, y_val),
                early_stopping_rounds=CAT_PATIENCE,
                use_best_model=True,
                verbose=False,
            )
            cat_train_probs = cat_final.predict_proba(X_train)[:, 1]
            cat_test_probs = cat_final.predict_proba(X_test)[:, 1]
            cat_train_ll = log_loss(y_train, cat_train_probs, labels=[0, 1])
            cat_test_ll = log_loss(y_test, cat_test_probs, labels=[0, 1])
            cat_best_ep = int(max(1, cat_final.get_best_iteration() + 1))

            # MLP CV
            best_mlp_score = float("inf")
            best_mlp_params = None
            best_mlp_fold_losses = None
            mlp_grid_records = []

            for gi, params in enumerate(MLP_GRID, start=1):
                fold_losses = []
                print(f"[Dataset {dataset_name}] [Seed {seed}] MLP grid {gi}/{len(MLP_GRID)} {params}")
                for fold_idx, (tr_idx, va_idx) in enumerate(skf.split(X_train, y_train), start=1):
                    Xtr_f, Xva_f = X_train[tr_idx], X_train[va_idx]
                    ytr_f, yva_f = y_train[tr_idx], y_train[va_idx]
                    fold_out = train_mlp_once(
                        Xtr_f,
                        ytr_f,
                        Xva_f,
                        yva_f,
                        params=params,
                        seed=seed,
                        max_epochs=MLP_MAX_EPOCHS,
                        patience=MLP_PATIENCE,
                        verbose_prefix=f"      [D={dataset_name} seed={seed} fold={fold_idx}]",
                    )
                    fold_losses.append(float(fold_out["best_val_logloss"]))
                    print(f"    fold {fold_idx}: best_val_logloss={fold_out['best_val_logloss']:.4f}, best_epoch={fold_out['best_epoch']}")

                mean_ll = float(np.mean(fold_losses))
                mlp_grid_records.append({
                    "params": {
                        "hidden": list(params["hidden"]),
                        "lr": float(params["lr"]),
                        "batch_size": int(params["batch_size"]),
                        "dropout": float(params["dropout"]),
                    },
                    "fold_val_loglosses": fold_losses,
                    "mean_val_logloss": mean_ll,
                })
                if mean_ll < best_mlp_score:
                    best_mlp_score = mean_ll
                    best_mlp_params = params
                    best_mlp_fold_losses = fold_losses

            print(f"[Dataset {dataset_name}] [Seed {seed}] Best MLP params={best_mlp_params}, cv_mean={best_mlp_score:.4f}")

            # MLP final fit on train, early stop on val
            mlp_final = train_mlp_once(
                X_train,
                y_train,
                X_val,
                y_val,
                params=best_mlp_params,
                seed=seed,
                max_epochs=MLP_MAX_EPOCHS,
                patience=MLP_PATIENCE,
                verbose_prefix=f"      [D={dataset_name} seed={seed} final]",
            )
            mlp_test_probs = predict_mlp(mlp_final["model"], mlp_final["scaler"], X_test)
            mlp_test_ll = log_loss(y_test, mlp_test_probs, labels=[0, 1])

            # store
            cat_seed_test_losses.append(float(cat_test_ll))
            mlp_seed_test_losses.append(float(mlp_test_ll))
            cat_seed_train_losses.append(float(cat_train_ll))
            mlp_seed_train_losses.append(float(mlp_final["train_logloss"]))
            cat_best_epochs.append(int(cat_best_ep))
            mlp_best_epochs.append(int(mlp_final["best_epoch"]))

            dres["cv_logs"]["catboost"][str(seed)] = {
                "grid_results": cat_grid_records,
                "selected_params": best_cat_params,
                "selected_fold_val_loglosses": best_cat_fold_losses,
                "selected_cv_mean_logloss": best_cat_score,
            }
            dres["cv_logs"]["mlp"][str(seed)] = {
                "grid_results": mlp_grid_records,
                "selected_params": {
                    "hidden": list(best_mlp_params["hidden"]),
                    "lr": float(best_mlp_params["lr"]),
                    "batch_size": int(best_mlp_params["batch_size"]),
                    "dropout": float(best_mlp_params["dropout"]),
                },
                "selected_fold_val_loglosses": best_mlp_fold_losses,
                "selected_cv_mean_logloss": best_mlp_score,
            }

            dres["selected_hyperparameters"]["catboost"][str(seed)] = best_cat_params
            dres["selected_hyperparameters"]["mlp"][str(seed)] = {
                "hidden": list(best_mlp_params["hidden"]),
                "lr": float(best_mlp_params["lr"]),
                "batch_size": int(best_mlp_params["batch_size"]),
                "dropout": float(best_mlp_params["dropout"]),
            }
            dres["per_seed_test_logloss"]["catboost"][str(seed)] = float(cat_test_ll)
            dres["per_seed_test_logloss"]["mlp"][str(seed)] = float(mlp_test_ll)
            dres["per_seed_train_logloss"]["catboost"][str(seed)] = float(cat_train_ll)
            dres["per_seed_train_logloss"]["mlp"][str(seed)] = float(mlp_final["train_logloss"])

            print(
                f"[Dataset {dataset_name}] [Seed {seed}] done in {time.time()-seed_t0:.1f}s | "
                f"Cat train/test={cat_train_ll:.4f}/{cat_test_ll:.4f} (best_iter={cat_best_ep}) | "
                f"MLP train/test={mlp_final['train_logloss']:.4f}/{mlp_test_ll:.4f} (best_epoch={mlp_final['best_epoch']})"
            )

            result["datasets"][dataset_name] = dres
            write_json(result)

        # per-dataset summary + sanity checks + convergence
        cat_arr = np.array(cat_seed_test_losses)
        mlp_arr = np.array(mlp_seed_test_losses)
        diffs = mlp_arr - cat_arr  # positive => catboost better

        t_stat, p_val = stats.ttest_rel(mlp_arr, cat_arr)
        mean_diff = float(np.mean(diffs))
        sem_diff = float(stats.sem(diffs)) if len(diffs) > 1 else 0.0
        if len(diffs) > 1:
            ci_low, ci_high = stats.t.interval(0.95, df=len(diffs)-1, loc=mean_diff, scale=sem_diff)
            ci_low, ci_high = float(ci_low), float(ci_high)
        else:
            ci_low, ci_high = mean_diff, mean_diff

        dres["summary"] = {
            "catboost_mean_logloss": float(np.mean(cat_arr)),
            "catboost_std_logloss": float(np.std(cat_arr, ddof=1)) if len(cat_arr) > 1 else 0.0,
            "mlp_mean_logloss": float(np.mean(mlp_arr)),
            "mlp_std_logloss": float(np.std(mlp_arr, ddof=1)) if len(mlp_arr) > 1 else 0.0,
            "mean_difference_mlp_minus_catboost": mean_diff,
            "difference_95ci": [ci_low, ci_high],
            "paired_t_statistic": float(t_stat),
            "paired_t_p_value_raw": float(p_val),
            "catboost_better_on_mean": bool(np.mean(cat_arr) < np.mean(mlp_arr)),
        }

        # sanity checks for this dataset
        cat_train_mean = float(np.mean(cat_seed_train_losses))
        mlp_train_mean = float(np.mean(mlp_seed_train_losses))
        cat_test_mean = float(np.mean(cat_seed_test_losses))
        mlp_test_mean = float(np.mean(mlp_seed_test_losses))

        d_sanity = [
            {
                "name": f"{dataset_name}_catboost_beats_trivial_baseline_on_train",
                "passes": bool(cat_train_mean < baseline_train),
                "cat_train_mean_logloss": cat_train_mean,
                "baseline_train_prior_logloss": float(baseline_train),
            },
            {
                "name": f"{dataset_name}_mlp_beats_trivial_baseline_on_train",
                "passes": bool(mlp_train_mean < baseline_train),
                "mlp_train_mean_logloss": mlp_train_mean,
                "baseline_train_prior_logloss": float(baseline_train),
            },
            {
                "name": f"{dataset_name}_catboost_test_beats_trivial_baseline",
                "passes": bool(cat_test_mean < baseline_test),
                "cat_test_mean_logloss": cat_test_mean,
                "baseline_test_prior_logloss": float(baseline_test),
            },
            {
                "name": f"{dataset_name}_mlp_test_beats_trivial_baseline",
                "passes": bool(mlp_test_mean < baseline_test),
                "mlp_test_mean_logloss": mlp_test_mean,
                "baseline_test_prior_logloss": float(baseline_test),
            },
        ]

        # additional check: train losses improved over baseline by clear margin
        d_sanity.append({
            "name": f"{dataset_name}_both_models_reduce_train_logloss_vs_baseline_margin",
            "passes": bool((baseline_train - cat_train_mean > 0.05) and (baseline_train - mlp_train_mean > 0.05)),
            "baseline_minus_cat_train": float(baseline_train - cat_train_mean),
            "baseline_minus_mlp_train": float(baseline_train - mlp_train_mean),
            "threshold": 0.05,
        })

        result["sanity_checks"].extend(d_sanity)

        # convergence tracking
        if "training_convergence" not in result:
            result["training_convergence"] = {}
        result["training_convergence"][dataset_name] = {
            "catboost": {
                "max_epochs": CAT_MAX_ITERS,
                "patience": CAT_PATIENCE,
                "best_epochs": [int(x) for x in cat_best_epochs],
            },
            "mlp": {
                "max_epochs": MLP_MAX_EPOCHS,
                "patience": MLP_PATIENCE,
                "best_epochs": [int(x) for x in mlp_best_epochs],
            },
        }

        cat_conv = convergence_check(cat_best_epochs, CAT_MAX_ITERS, CAT_PATIENCE)
        mlp_conv = convergence_check(mlp_best_epochs, MLP_MAX_EPOCHS, MLP_PATIENCE)
        result["sanity_checks"].append({
            "name": f"{dataset_name}_catboost_convergence_not_at_epoch_ceiling",
            "passes": bool(cat_conv["passes"]),
            **cat_conv,
        })
        result["sanity_checks"].append({
            "name": f"{dataset_name}_mlp_convergence_not_at_epoch_ceiling",
            "passes": bool(mlp_conv["passes"]),
            **mlp_conv,
        })

        result["datasets"][dataset_name] = dres
        write_json(result)

    # Step 7 & 8: statistical tests with Bonferroni over multiple comparisons
    print("\n[Step 7/8] Statistical comparison and significance summary...")
    dataset_names = list(result["datasets"].keys())
    per_dataset_tests = {}
    raw_ps = []

    pooled_cat = []
    pooled_mlp = []

    for dname in dataset_names:
        dres = result["datasets"][dname]
        cat_arr = np.array([dres["per_seed_test_logloss"]["catboost"][str(s)] for s in SEEDS], dtype=float)
        mlp_arr = np.array([dres["per_seed_test_logloss"]["mlp"][str(s)] for s in SEEDS], dtype=float)
        pooled_cat.extend(list(cat_arr))
        pooled_mlp.extend(list(mlp_arr))

        t_stat, p_val = stats.ttest_rel(mlp_arr, cat_arr)
        per_dataset_tests[dname] = {
            "t_statistic": float(t_stat),
            "p_value_raw": float(p_val),
            "mean_catboost_logloss": float(np.mean(cat_arr)),
            "mean_mlp_logloss": float(np.mean(mlp_arr)),
        }
        raw_ps.append(float(p_val))

    pooled_cat = np.array(pooled_cat, dtype=float)
    pooled_mlp = np.array(pooled_mlp, dtype=float)
    pooled_t, pooled_p = stats.ttest_rel(pooled_mlp, pooled_cat)
    raw_ps.append(float(pooled_p))

    m_tests = len(raw_ps)
    corrected_ps = [min(1.0, p * m_tests) for p in raw_ps]

    # assign corrected p's
    for idx, dname in enumerate(dataset_names):
        per_dataset_tests[dname]["p_value_bonferroni"] = corrected_ps[idx]
        per_dataset_tests[dname]["significant_0_05"] = bool(corrected_ps[idx] < 0.05)

    pooled_diff = pooled_mlp - pooled_cat
    pooled_mean_diff = float(np.mean(pooled_diff))
    pooled_sem = float(stats.sem(pooled_diff)) if len(pooled_diff) > 1 else 0.0
    if len(pooled_diff) > 1:
        p_ci_low, p_ci_high = stats.t.interval(0.95, df=len(pooled_diff)-1, loc=pooled_mean_diff, scale=pooled_sem)
        p_ci_low, p_ci_high = float(p_ci_low), float(p_ci_high)
    else:
        p_ci_low = pooled_mean_diff
        p_ci_high = pooled_mean_diff

    result["statistical_test"] = {
        "test": "paired_t_test",
        "comparison": "MLP logloss vs CatBoost logloss (paired)",
        "multiple_comparisons": {
            "n_comparisons": int(m_tests),
            "method": "bonferroni",
        },
        "per_dataset": per_dataset_tests,
        "pooled_across_dataset_seed_pairs": {
            "n_pairs": int(len(pooled_diff)),
            "t_statistic": float(pooled_t),
            "p_value_raw": float(pooled_p),
            "p_value_bonferroni": float(corrected_ps[-1]),
            "significant_0_05": bool(corrected_ps[-1] < 0.05),
            "mean_difference_mlp_minus_catboost": pooled_mean_diff,
            "difference_95ci": [p_ci_low, p_ci_high],
            "interpretation": "Positive mean difference means CatBoost has lower logloss.",
        },
    }

    # Aggregate summary
    cat_means = []
    mlp_means = []
    for dname in dataset_names:
        cat_means.append(result["datasets"][dname]["summary"]["catboost_mean_logloss"])
        mlp_means.append(result["datasets"][dname]["summary"]["mlp_mean_logloss"])

    cat_means = np.array(cat_means, dtype=float)
    mlp_means = np.array(mlp_means, dtype=float)

    result["summary"] = {
        "n_datasets": int(len(dataset_names)),
        "datasets_evaluated": dataset_names,
        "per_dataset": {d: result["datasets"][d]["summary"] for d in dataset_names},
        "mean_of_dataset_means_catboost": float(np.mean(cat_means)) if len(cat_means) else None,
        "mean_of_dataset_means_mlp": float(np.mean(mlp_means)) if len(mlp_means) else None,
        "catboost_better_on_majority_of_datasets": bool(np.sum(cat_means < mlp_means) > len(cat_means) / 2) if len(cat_means) else False,
        "hypothesis_supported": bool((corrected_ps[-1] < 0.05) and (pooled_mean_diff > 0.0)),
        "hypothesis_verdict": "supported" if ((corrected_ps[-1] < 0.05) and (pooled_mean_diff > 0.0)) else "not_supported",
    }

    if len(dataset_names) < 2:
        result["warnings"].append("Only one dataset evaluated; generalization to small tabular datasets is limited.")
    if len(SEEDS) < 5:
        result["warnings"].append("Fewer than 5 seeds used; statistical power is limited.")

    result["runtime_seconds"] = float(time.time() - t0)

    # plot
    make_plot(result, result["warnings"])

    write_json(result)
    print("\nExperiment completed successfully.")
    print(json.dumps(result["summary"], indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        tb = traceback.format_exc()
        fallback = {
            "dataset_used": "unknown (execution failed before finalization)",
            "deviations": [],
            "warnings": [f"Fatal error: {repr(e)}", tb],
        }
        try:
            with open(OUTPUT_PATH, "w") as f:
                json.dump(fallback, f, indent=2)
        except Exception:
            pass
        print(tb)
        raise

```
