# Eenheid 24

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

**Uitvoering geslaagd:** True (pogingen: 4)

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
| ionosphere/catboost | 1500 | 5 | 0 | 1351 |
| ionosphere/mlp | 300 | 5 | 0 | 261 |
| breast-w/catboost | 1500 | 5 | 0 | 1351 |
| breast-w/mlp | 300 | 5 | 0 | 261 |
| heart-statlog/catboost | 1500 | 5 | 0 | 1351 |
| heart-statlog/mlp | 300 | 5 | 0 | 261 |
| diabetes/catboost | 1500 | 5 | 0 | 1351 |
| diabetes/mlp | 300 | 5 | 0 | 261 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: OpenML datasets ionosphere, breast-w, heart-statlog, diabetes", "experiment": {"topic": "Gradient-boosted trees versus neural networks on small tabular datasets", "research_question": "Does CatBoost achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets?", "seeds": ["... (5 van 5 items weggelaten; mean=2.0, min=0, max=4)"], "split": "70% train / 15% validation / 15% test (stratified)", "cv_folds": 5, "catboost_grid_size": 12, "mlp_grid_size": 12, "catboost_max_iterations": 1500, "catboost_patience": 80, "mlp_max_epochs": 300, "mlp_patience": 40}, "step1_dataset_verification": {"platform_checked": "OpenML", "criteria": {"max_samples": 10000, "max_features": 50}, "candidates_checked": {"ionosphere": {"available": true, "parser_used": "auto", "n_samples": 351, "n_features": 34, "n_classes": 2, "class_distribution": {"0": 126, "1": 225}, "meets_small_criteria": true, "load_time_s": 2.908}, "breast-w": {"available": true, "parser_used": "auto", "n_samples": 699, "n_features": 9, "n_classes": 2, "class_distribution": {"0": 458, "1": 241}, "meets_small_criteria": true, "load_time_s": 2.656}, "heart-statlog": {"available": true, "parser_used": "auto", "n_samples": 270, "n_features": 13, "n_classes": 2, "class_distribution": {"0": 150, "1": 120}, "meets_small_criteria": true, "load_time_s": 3.074}, "diabetes": {"available": true, "parser_used": "auto", "n_samples": 768, "n_features": 8, "n_classes": 2, "class_distribution": {"0": 500, "1": 268}, "meets_small_criteria": true, "load_time_s": 4.135}, "glass": {"available": true, "parser_used": "auto", "n_samples": 214, "n_features": 9, "n_classes": 6, "class_distribution": {"0": 70, "1": 76, "2": 13, "3": 29, "4": 9, "5": 17}, "meets_small_criteria": true, "load_time_s": 4.044}, "climate-model-simulation-crashes": {"available": true, "parser_used": "liac-arff", "n_samples": 540, "n_features": 20, "n_classes": 2, "class_distribution": {"0": 46, "1": 494}, "meets_small_criteria": true, "load_time_s": 5.631}}, "selected_datasets": ["... (4 van 4 items weggelaten)"]}, "datasets": {"ionosphere": {"shape": {"n_samples": 351, "n_features": 34, "n_classes": 2}, "split_sizes": {"train": 245, "val": 53, "test": 53}, "class_distribution": {"0": 126, "1": 225}, "baseline_logloss": {"train_prior": 0.653, "val_prior": 0.653, "test_prior": 0.653}, "cv_logs": {"catboost": {"0": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.177, min=0.063, max=0.312)"], "selected_cv_mean_logloss": 0.177}, "1": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.152, min=0.057, max=0.22)"], "selected_cv_mean_logloss": 0.152}, "2": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 3}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.185, min=0.085, max=0.299)"], "selected_cv_mean_logloss": 0.185}, "3": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.187, min=0.085, max=0.367)"], "selected_cv_mean_logloss": 0.187}, "4": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.12, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.163, min=0.091, max=0.253)"], "selected_cv_mean_logloss": 0.163}}, "mlp": {"0": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.125, min=0.026, max=0.269)"], "selected_cv_mean_logloss": 0.125}, "1": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.123, min=0.029, max=0.233)"], "selected_cv_mean_logloss": 0.123}, "2": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.151, min=0.094, max=0.229)"], "selected_cv_mean_logloss": 0.151}, "3": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.194, min=0.035, max=0.46)"], "selected_cv_mean_logloss": 0.194}, "4": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.139, min=0.088, max=0.227)"], "selected_cv_mean_logloss": 0.139}}}, "selected_hyperparameters": {"catboost": {"0": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 1}, "1": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 1}, "2": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 3}, "3": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 1}, "4": {"depth": 4, "learning_rate": 0.12, "l2_leaf_reg": 1}}, "mlp": {"0": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "1": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "2": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "3": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "4": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.003, "batch_size": 32, "dropout": 0.0}}}, "per_seed_train_logloss": {"catboost": {"0": 0.056, "1": 0.042, "2": 0.048, "3": 0.042, "4": 0.104}, "mlp": {"0": 0.1, "1": 0.105, "2": 0.138, "3": 0.157, "4": 0.177}}, "per_seed_test_logloss": {"catboost": {"0": 0.171, "1": 0.181, "2": 0.166, "3": 0.171, "4": 0.219}, "mlp": {"0": 0.153, "1": 0.148, "2": 0.186, "3": 0.19, "4": 0.189}}, "summary": {"catboost_mean_logloss": 0.182, "catboost_std_logloss": 0.021, "mlp_mean_logloss": 0.173, "mlp_std_logloss": 0.021, "mean_difference_mlp_minus_catboost": -0.008, "difference_95ci": ["... (2 van 2 items weggelaten; mean=-0.008, min=-0.041, max=0.024)"], "paired_t_statistic": -0.719, "paired_t_p_value_raw": 0.512, "catboost_better_on_mean": false}}, "breast-w": {"shape": {"n_samples": 699, "n_features": 9, "n_classes": 2}, "split_sizes": {"train": 489, "val": 105, "test": 105}, "class_distribution": {"0": 458, "1": 241}, "baseline_logloss": {"train_prior": 0.645, "val_prior": 0.643, "test_prior": 0.643}, "cv_logs": {"catboost": {"0": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 6, "learning_rate": 0.07, "l2_leaf_reg": 3}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.092, min=0.045, max=0.144)"], "selected_cv_mean_logloss": 0.092}, "1": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 6, "learning_rate": 0.03, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.088, min=0.062, max=0.111)"], "selected_cv_mean_logloss": 0.088}, "2": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 6, "learning_rate": 0.12, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.088, min=0.062, max=0.114)"], "selected_cv_mean_logloss": 0.088}, "3": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.082, min=0.036, max=0.117)"], "selected_cv_mean_logloss": 0.082}, "4": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.12, "l2_leaf_reg": 3}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.097, min=0.074, max=0.137)"], "selected_cv_mean_logloss": 0.097}}, "mlp": {"0": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.076, min=0.007, max=0.13)"], "selected_cv_mean_logloss": 0.076}, "1": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [32], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.081, min=0.059, max=0.105)"], "selected_cv_mean_logloss": 0.081}, "2": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [32], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.08, min=0.043, max=0.122)"], "selected_cv_mean_logloss": 0.08}, "3": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [64], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.076, min=0.041, max=0.113)"], "selected_cv_mean_logloss": 0.076}, "4": {"grid_results": ["... (12 van 12 items weggelaten)"], "selected_params": {"hidden": [64], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": ["... (5 van 5 items weggelaten; mean=0.081, min=0.064, max=0.101)"], "selected_cv_mean_logloss": 0.081}}}, "selected_hyperparameters": {"catboost": {"0": {"depth": 6, "learning_rate": 0.07, "l2_leaf_reg": 3}, "1": {"depth": 6, "learning_rate": 0.03, "l2_leaf_reg": 1}, "2": {"depth": 6, "learning_rate": 0.12, "l2_leaf_reg": 1}, "3": {"depth": 4, "learning_rate": 0.07, "l2_leaf_reg": 1}, "4": {"depth": 4, "learning_rate": 0.12, "l2_leaf_reg": 3}}, "mlp": {"0": {"hidden": ["... (2 van 2 items weggelaten; mean=48.0, min=32, max=64)"], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "1": {"hidden": [32], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "2": {"hidden": [32], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "3": {"hidden": [64], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "4": {"hidden": [64], "lr": 0.003, "batch_size": 32, "dropout": 0.0}}}, "per_seed_train_logloss": {"catboost": {"0": 0.011, "1": 0.005, "2": 0.004, "3": 0.03, "4": 0.037}, "mlp": {"0": 0.048, "1": 0.058, "2": 0.073, "3": 0.05, "4": 0.042}}, "per_seed_test_logloss": {"catboost": {"0": 0.122, "1": 0.135, "2": 0.155, "3": 0.097, "4": 0.094}, "mlp": {"0": 0.109, "1": 0.095, "2": 0.087, "3": 0.097, "4": 0.092}}, "summary": {"catboost_mean_logloss": 0.121, "catboost_std_logloss": 0.026, "mlp_mean_logloss": 0.096, "mlp_std_logloss": 0.008, "mean_difference_mlp_minus_catboost": -0.025, "difference_95ci": ["... (2 van 2 items weggelaten; mean=-0.025, min=-0.061, max=0.011)"], "paired_t_statistic": -1.906, "paired_t_p_value_raw": 0.129, "catboost_better_on_mean": false}}, "heart-statlog": {"shape": {"n_samples": 270, "n_features": 13, "n_classes": 2}, "split_sizes": {"train": 188, "val": 41, "test": 41}, "class_distribution": {"0": 150, "1": 120}, "baseline_logloss": {"train_prior": 0.687, "val_prior": 0.686, "test_prior": 0.686}, "cv_logs": {"c ... [afgekapt, 12004 tekens weggelaten]
```

## Stdout (laatste 3000 tekens)

```
=0.0002 val_ll=0.0010 best=0.0010
    [D=wine S=4 G=11 F=3] epoch=160 train_ll=0.0000 val_ll=0.0004 best=0.0004
   fold=3 best_val_logloss=0.0002 best_epoch=217
    [D=wine S=4 G=11 F=4] epoch=1 train_ll=0.8897 val_ll=0.8763 best=0.8763
    [D=wine S=4 G=11 F=4] epoch=80 train_ll=0.0002 val_ll=0.0008 best=0.0008
    [D=wine S=4 G=11 F=4] epoch=160 train_ll=0.0001 val_ll=0.0003 best=0.0003
   fold=4 best_val_logloss=0.0002 best_epoch=220
    [D=wine S=4 G=11 F=5] epoch=1 train_ll=0.8644 val_ll=0.8825 best=0.8825
    [D=wine S=4 G=11 F=5] early stop epoch=41 patience=30
   fold=5 best_val_logloss=0.0293 best_epoch=11
[D=wine S=4] MLP grid 12/12 params={'hidden': (64, 32), 'lr': 0.003, 'batch_size': 32, 'dropout': 0.0}
    [D=wine S=4 G=12 F=1] epoch=1 train_ll=0.9520 val_ll=0.9464 best=0.9464
    [D=wine S=4 G=12 F=1] early stop epoch=47 patience=30
   fold=1 best_val_logloss=0.1212 best_epoch=17
    [D=wine S=4 G=12 F=2] epoch=1 train_ll=1.0190 val_ll=1.0160 best=1.0160
    [D=wine S=4 G=12 F=2] epoch=80 train_ll=0.0007 val_ll=0.0057 best=0.0057
    [D=wine S=4 G=12 F=2] epoch=160 train_ll=0.0002 val_ll=0.0026 best=0.0026
   fold=2 best_val_logloss=0.0017 best_epoch=220
    [D=wine S=4 G=12 F=3] epoch=1 train_ll=0.9691 val_ll=0.9718 best=0.9718
    [D=wine S=4 G=12 F=3] epoch=80 train_ll=0.0006 val_ll=0.0018 best=0.0018
    [D=wine S=4 G=12 F=3] epoch=160 train_ll=0.0001 val_ll=0.0007 best=0.0007
   fold=3 best_val_logloss=0.0004 best_epoch=220
    [D=wine S=4 G=12 F=4] epoch=1 train_ll=0.8761 val_ll=0.8842 best=0.8842
    [D=wine S=4 G=12 F=4] epoch=80 train_ll=0.0005 val_ll=0.0009 best=0.0009
    [D=wine S=4 G=12 F=4] epoch=160 train_ll=0.0001 val_ll=0.0003 best=0.0003
   fold=4 best_val_logloss=0.0002 best_epoch=220
    [D=wine S=4 G=12 F=5] epoch=1 train_ll=0.9501 val_ll=0.9632 best=0.9632
    [D=wine S=4 G=12 F=5] early stop epoch=51 patience=30
   fold=5 best_val_logloss=0.0662 best_epoch=21
[D=wine S=4] Best MLP params={'hidden': (64,), 'lr': 0.003, 'batch_size': 32, 'dropout': 0.0} cv_mean=0.0379
    [D=wine S=4 FINAL] epoch=1 train_ll=0.8721 val_ll=0.8728 best=0.8728
    [D=wine S=4 FINAL] epoch=80 train_ll=0.0026 val_ll=0.0135 best=0.0135
    [D=wine S=4 FINAL] epoch=160 train_ll=0.0007 val_ll=0.0087 best=0.0087
[D=wine S=4] done in 204.5s | Cat train/test=0.0009/0.0124 (best_iter=1497) | MLP train/test=0.0004/0.0338 (best_epoch=217)

[Step 7/8] Statistical tests + final summary
Plot saved to /app/plot.png
Final summary:
{
  "n_datasets": 5,
  "datasets_evaluated": [
    "ionosphere",
    "breast-w",
    "heart-statlog",
    "glass",
    "wine"
  ],
  "mean_of_dataset_means_catboost": 0.2898527665200314,
  "std_of_dataset_means_catboost": 0.2931277719330326,
  "mean_of_dataset_means_mlp": 0.3134977973625063,
  "std_of_dataset_means_mlp": 0.33374299509975897,
  "catboost_better_on_dataset_count": 3,
  "mlp_better_on_dataset_count": 2,
  "hypothesis_verdict": "inconclusive",
  "hypothesis_supported": false,
  "hypothesis_refuted": false
}

```

## Code

```python
import json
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

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"
torch.set_num_threads(2)

SEEDS = [0, 1, 2, 3, 4]
N_SPLITS_CV = 5

DATASET_CANDIDATES = ["ionosphere", "breast-w", "heart-statlog", "glass", "wine", "iris"]
PREFERRED_ORDER = ["ionosphere", "breast-w", "heart-statlog", "glass", "wine", "iris"]
MAX_DATASETS = 5

CAT_GRID = [
    {"depth": d, "learning_rate": lr, "l2_leaf_reg": l2}
    for d in [4, 6]
    for lr in [0.03, 0.07, 0.12]
    for l2 in [1, 3]
]
CAT_MAX_ITERS = 1500
CAT_PATIENCE = 80

MLP_GRID = [
    {"hidden": h, "lr": lr, "batch_size": bs, "dropout": 0.0}
    for h in [(32,), (64,), (64, 32)]
    for lr in [1e-3, 3e-3]
    for bs in [16, 32]
]
MLP_MAX_EPOCHS = 220
MLP_PATIENCE = 30


def write_json(payload):
    with open(OUTPUT_PATH, "w") as f:
        json.dump(payload, f, indent=2)


def convergence_tail_window(max_epochs, patience):
    return max(patience, int(np.ceil(0.1 * max_epochs)), 2)


def convergence_check(best_epochs, max_epochs, patience):
    tail = convergence_tail_window(max_epochs, patience)
    if len(best_epochs) == 0:
        return {"passes": False, "reason": "no epochs recorded", "tail_window": int(tail), "fraction_in_tail": None}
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


def load_openml_dataset(name):
    last_err = None
    for parser in ["auto", "liac-arff"]:
        try:
            X_df, y_ser = fetch_openml(name=name, version=1, as_frame=True, return_X_y=True, parser=parser)
            X_df = pd.get_dummies(X_df, drop_first=False)
            X_df = X_df.replace([np.inf, -np.inf], np.nan)
            X = SimpleImputer(strategy="median").fit_transform(X_df).astype(np.float32)
            y = LabelEncoder().fit_transform(np.asarray(y_ser).astype(str))
            return X, y, parser
        except Exception as e:
            last_err = e
    raise RuntimeError(f"Failed to load {name}: {repr(last_err)}")


class MLPClassifier(nn.Module):
    def __init__(self, input_dim, hidden_layers, n_classes, dropout=0.0):
        super().__init__()
        layers = []
        prev = input_dim
        for h in hidden_layers:
            layers += [nn.Linear(prev, h), nn.ReLU()]
            if dropout > 0:
                layers.append(nn.Dropout(dropout))
            prev = h
        layers.append(nn.Linear(prev, n_classes))
        self.net = nn.Sequential(*layers)

    def forward(self, x):
        return self.net(x)


def train_mlp_once(X_train, y_train, X_val, y_val, n_classes, params, seed, max_epochs, patience, verbose_prefix=""):
    np.random.seed(seed)
    torch.manual_seed(seed)

    scaler = StandardScaler()
    Xtr = scaler.fit_transform(X_train)
    Xva = scaler.transform(X_val)

    Xtr_t = torch.tensor(Xtr, dtype=torch.float32)
    ytr_t = torch.tensor(y_train, dtype=torch.long)
    Xva_t = torch.tensor(Xva, dtype=torch.float32)

    gen = torch.Generator()
    gen.manual_seed(seed)
    dl = DataLoader(TensorDataset(Xtr_t, ytr_t), batch_size=params["batch_size"], shuffle=True, generator=gen)

    model = MLPClassifier(X_train.shape[1], params["hidden"], n_classes, params["dropout"])
    opt = torch.optim.Adam(model.parameters(), lr=params["lr"])
    crit = nn.CrossEntropyLoss()

    best_val = float("inf")
    best_epoch = 1
    best_state = None
    bad_epochs = 0
    labels_list = list(range(n_classes))

    train_curve, val_curve = [], []

    for epoch in range(1, max_epochs + 1):
        model.train()
        run_loss = 0.0
        nb = 0
        for xb, yb in dl:
            opt.zero_grad()
            logits = model(xb)
            loss = crit(logits, yb)
            loss.backward()
            opt.step()
            run_loss += loss.item()
            nb += 1

        model.eval()
        with torch.no_grad():
            tr_probs = torch.softmax(model(Xtr_t), dim=1).cpu().numpy()
            va_probs = torch.softmax(model(Xva_t), dim=1).cpu().numpy()

        tr_ll = float(log_loss(y_train, tr_probs, labels=labels_list))
        va_ll = float(log_loss(y_val, va_probs, labels=labels_list))
        train_curve.append(tr_ll)
        val_curve.append(va_ll)

        if va_ll < best_val - 1e-7:
            best_val = va_ll
            best_epoch = int(epoch)
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            bad_epochs = 0
        else:
            bad_epochs += 1

        if epoch == 1 or epoch % 80 == 0:
            print(f"{verbose_prefix} epoch={epoch} train_ll={tr_ll:.4f} val_ll={va_ll:.4f} best={best_val:.4f}")

        if bad_epochs >= patience:
            print(f"{verbose_prefix} early stop epoch={epoch} patience={patience}")
            break

    if best_state is not None:
        model.load_state_dict(best_state)

    model.eval()
    with torch.no_grad():
        tr_probs = torch.softmax(model(Xtr_t), dim=1).cpu().numpy()
        va_probs = torch.softmax(model(Xva_t), dim=1).cpu().numpy()

    return {
        "model": model,
        "scaler": scaler,
        "best_val_logloss": float(best_val),
        "best_epoch": int(best_epoch),
        "train_logloss": float(log_loss(y_train, tr_probs, labels=labels_list)),
        "val_logloss": float(log_loss(y_val, va_probs, labels=labels_list)),
        "train_curve": train_curve,
        "val_curve": val_curve,
    }


def predict_mlp(model, scaler, X):
    Xt = torch.tensor(scaler.transform(X), dtype=torch.float32)
    model.eval()
    with torch.no_grad():
        probs = torch.softmax(model(Xt), dim=1).cpu().numpy()
    return probs


def make_plot(results, warnings_list):
    try:
        dnames = list(results.get("datasets", {}).keys())
        if len(dnames) == 0:
            warnings_list.append("No datasets available for plotting.")
            return
        cat_means = [results["datasets"][d]["summary"]["catboost_mean_logloss"] for d in dnames]
        mlp_means = [results["datasets"][d]["summary"]["mlp_mean_logloss"] for d in dnames]
        cat_stds = [results["datasets"][d]["summary"]["catboost_std_logloss"] for d in dnames]
        mlp_stds = [results["datasets"][d]["summary"]["mlp_std_logloss"] for d in dnames]

        x = np.arange(len(dnames))
        w = 0.38
        fig, ax = plt.subplots(figsize=(11, 5))
        ax.bar(x - w / 2, cat_means, w, yerr=cat_stds, capsize=4, label="CatBoost", color="#4C72B0", alpha=0.85)
        ax.bar(x + w / 2, mlp_means, w, yerr=mlp_stds, capsize=4, label="MLP", color="#DD8452", alpha=0.85)
        ax.set_xticks(x)
        ax.set_xticklabels(dnames, rotation=20)
        ax.set_ylabel("Test logloss (mean ± std across seeds)")
        ax.set_title("CatBoost vs MLP on small OpenML tabular datasets")
        ax.grid(axis="y", alpha=0.3)
        ax.legend()
        fig.tight_layout()
        fig.savefig(PLOT_PATH, dpi=150)
        plt.close(fig)
        print(f"Plot saved to {PLOT_PATH}")
    except Exception as e:
        warnings_list.append(f"Plot generation failed: {repr(e)}")
        print("WARNING: plot generation failed", repr(e))


def main():
    start = time.time()

    result = {
        "dataset_used": None,
        "experiment": {
            "topic": "Gradient-boosted trees versus neural networks on small tabular datasets",
            "research_question": "Does CatBoost achieve a lower logloss compared to well-tuned Multilayer Perceptrons (MLPs) on small tabular datasets?",
            "seeds": SEEDS,
            "split": "70% train / 15% validation / 15% test (stratified)",
            "cv_folds": N_SPLITS_CV,
            "catboost_grid_size": len(CAT_GRID),
            "mlp_grid_size": len(MLP_GRID),
            "catboost_max_iterations": CAT_MAX_ITERS,
            "catboost_patience": CAT_PATIENCE,
            "mlp_max_epochs": MLP_MAX_EPOCHS,
            "mlp_patience": MLP_PATIENCE,
        },
        "step1_dataset_verification": {
            "platform_checked": "OpenML",
            "criteria": {"max_samples": 10000, "max_features": 50},
            "candidates_checked": {},
            "selected_datasets": [],
        },
        "datasets": {},
        "training_convergence": {},
        "sanity_checks": [],
        "statistical_test": {},
        "summary": {},
        "deviations": [],
        "warnings": [],
    }
    write_json(result)

    print("[Step 1] Checking OpenML small tabular dataset availability...")
    loaded_cache = {}

    for name in DATASET_CANDIDATES:
        t0 = time.time()
        try:
            X, y, parser = load_openml_dataset(name)
            cls, cnt = np.unique(y, return_counts=True)
            meta = {
                "available": True,
                "parser_used": parser,
                "n_samples": int(X.shape[0]),
                "n_features": int(X.shape[1]),
                "n_classes": int(len(cls)),
                "class_distribution": {str(int(k)): int(v) for k, v in zip(cls, cnt)},
                "meets_small_criteria": bool(X.shape[0] < 10000 and X.shape[1] < 50),
                "load_time_s": float(time.time() - t0),
            }
            result["step1_dataset_verification"]["candidates_checked"][name] = meta
            loaded_cache[name] = (X, y)
            print(f"  - {name}: OK shape={X.shape}, classes={len(cls)}, parser={parser}, small={meta['meets_small_criteria']}")
        except Exception as e:
            result["step1_dataset_verification"]["candidates_checked"][name] = {
                "available": False,
                "error": repr(e),
                "load_time_s": float(time.time() - t0),
            }
            print(f"  - {name}: FAILED {repr(e)}")

    selected = []
    for name in PREFERRED_ORDER:
        if name in loaded_cache:
            X, y = loaded_cache[name]
            if X.shape[0] < 10000 and X.shape[1] < 50:
                selected.append(name)
        if len(selected) >= MAX_DATASETS:
            break

    if len(selected) == 0:
        print("WARNING: No real OpenML dataset available; synthetic fallback will be used.")
        result["warnings"].append("No suitable OpenML dataset reachable; synthetic fallback used.")
        X_syn, y_syn = make_classification(
            n_samples=3000,
            n_features=20,
            n_informative=12,
            n_redundant=4,
            n_classes=2,
            class_sep=1.2,
            random_state=42,
        )
        loaded_cache = {"synthetic_fallback": (X_syn.astype(np.float32), y_syn.astype(int))}
        selected = ["synthetic_fallback"]
        result["dataset_used"] = "synthetisch: sklearn.make_classification(n=3000, d=20) door ontbrekende OpenML-beschikbaarheid"
        result["deviations"].append({
            "spec_step": "Step 2 (real-world dataset)",
            "done_instead": "Synthetic fallback dataset",
            "reason": "No suitable OpenML dataset could be loaded",
        })
    else:
        result["dataset_used"] = "echt: OpenML datasets " + ", ".join(selected)

    result["step1_dataset_verification"]["selected_datasets"] = selected
    write_json(result)

    print("\n[Step 2-6] Model tuning and evaluation...")

    for dname in selected:
        print("\n" + "=" * 88)
        print(f"[Dataset] {dname}")
        X, y = loaded_cache[dname]
        X = np.asarray(X, dtype=np.float32)
        y = np.asarray(y, dtype=int)
        labels = sorted([int(v) for v in np.unique(y)])
        n_classes = len(labels)

        X_trv, X_test, y_trv, y_test = train_test_split(X, y, test_size=0.15, random_state=42, stratify=y)
        X_train, X_val, y_train, y_val = train_test_split(
            X_trv, y_trv, test_size=(0.15 / 0.85), random_state=42, stratify=y_trv
        )
        print(f"Split sizes train/val/test = {len(X_train)}/{len(X_val)}/{len(X_test)}, classes={n_classes}")

        class_counts = np.bincount(y_train, minlength=n_classes).astype(float)
        priors = np.clip(class_counts / class_counts.sum(), 1e-9, 1.0)
        priors /= priors.sum()

        base_train = float(log_loss(y_train, np.tile(priors, (len(y_train), 1)), labels=labels))
        base_val = float(log_loss(y_val, np.tile(priors, (len(y_val), 1)), labels=labels))
        base_test = float(log_loss(y_test, np.tile(priors, (len(y_test), 1)), labels=labels))
        print(f"Baseline logloss train/val/test = {base_train:.4f}/{base_val:.4f}/{base_test:.4f}")

        dres = {
            "shape": {"n_samples": int(X.shape[0]), "n_features": int(X.shape[1]), "n_classes": int(n_classes)},
            "split_sizes": {"train": int(len(X_train)), "val": int(len(X_val)), "test": int(len(X_test))},
            "class_distribution": {str(int(k)): int(v) for k, v in zip(*np.unique(y, return_counts=True))},
            "baseline_logloss": {"train_prior": base_train, "val_prior": base_val, "test_prior": base_test},
            "cv_logs": {"catboost": {}, "mlp": {}},
            "selected_hyperparameters": {"catboost": {}, "mlp": {}},
            "per_seed_train_logloss": {"catboost": {}, "mlp": {}},
            "per_seed_test_logloss": {"catboost": {}, "mlp": {}},
            "summary": {},
        }

        cat_test_losses, mlp_test_losses = [], []
        cat_train_losses, mlp_train_losses = [], []
        cat_best_epochs, mlp_best_epochs = [], []

        for seed in SEEDS:
            seed_t = time.time()
            print("\n" + "-" * 70)
            print(f"[Dataset={dname}] Seed={seed}")
            skf = StratifiedKFold(n_splits=N_SPLITS_CV, shuffle=True, random_state=seed)

            # CatBoost CV
            cat_loss = "Logloss" if n_classes == 2 else "MultiClass"
            best_cat_score = float("inf")
            best_cat_params = None
            best_cat_fold_losses = None
            cat_grid_records = []

            for gi, params in enumerate(CAT_GRID, start=1):
                fold_losses = []
                fold_iters = []
                print(f"[D={dname} S={seed}] CatBoost grid {gi}/{len(CAT_GRID)} params={params}")
                for fi, (tr_idx, va_idx) in enumerate(skf.split(X_train, y_train), start=1):
                    Xtr_f, Xva_f = X_train[tr_idx], X_train[va_idx]
                    ytr_f, yva_f = y_train[tr_idx], y_train[va_idx]
                    model = CatBoostClassifier(
                        iterations=CAT_MAX_ITERS,
                        loss_function=cat_loss,
                        eval_metric=cat_loss,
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
                    probs = model.predict_proba(Xva_f)
                    ll = float(log_loss(yva_f, probs, labels=labels))
                    bi = int(max(1, model.get_best_iteration() + 1))
                    fold_losses.append(ll)
                    fold_iters.append(bi)
                    print(f"   fold={fi} val_logloss={ll:.4f} best_iter={bi}")

                mean_ll = float(np.mean(fold_losses))
                cat_grid_records.append({
                    "params": params,
                    "fold_val_loglosses": [float(x) for x in fold_losses],
                    "fold_best_iterations": [int(x) for x in fold_iters],
                    "mean_val_logloss": mean_ll,
                })
                if mean_ll < best_cat_score:
                    best_cat_score = mean_ll
                    best_cat_params = params
                    best_cat_fold_losses = [float(x) for x in fold_losses]

            print(f"[D={dname} S={seed}] Best CatBoost params={best_cat_params} cv_mean={best_cat_score:.4f}")
            cat_final = CatBoostClassifier(
                iterations=CAT_MAX_ITERS,
                loss_function=cat_loss,
                eval_metric=cat_loss,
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
            cat_best_iter = int(max(1, cat_final.get_best_iteration() + 1))
            cat_train_ll = float(log_loss(y_train, cat_final.predict_proba(X_train), labels=labels))
            cat_test_ll = float(log_loss(y_test, cat_final.predict_proba(X_test), labels=labels))

            # MLP CV
            best_mlp_score = float("inf")
            best_mlp_params = None
            best_mlp_fold_losses = None
            mlp_grid_records = []

            for gi, params in enumerate(MLP_GRID, start=1):
                fold_losses = []
                fold_epochs = []
                print(f"[D={dname} S={seed}] MLP grid {gi}/{len(MLP_GRID)} params={params}")
                for fi, (tr_idx, va_idx) in enumerate(skf.split(X_train, y_train), start=1):
                    Xtr_f, Xva_f = X_train[tr_idx], X_train[va_idx]
                    ytr_f, yva_f = y_train[tr_idx], y_train[va_idx]
                    out = train_mlp_once(
                        X_train=Xtr_f,
                        y_train=ytr_f,
                        X_val=Xva_f,
                        y_val=yva_f,
                        n_classes=n_classes,
                        params=params,
                        seed=seed * 1000 + gi * 10 + fi,
                        max_epochs=MLP_MAX_EPOCHS,
                        patience=MLP_PATIENCE,
                        verbose_prefix=f"    [D={dname} S={seed} G={gi} F={fi}]",
                    )
                    fold_losses.append(float(out["best_val_logloss"]))
                    fold_epochs.append(int(out["best_epoch"]))
                    print(f"   fold={fi} best_val_logloss={out['best_val_logloss']:.4f} best_epoch={out['best_epoch']}")

                mean_ll = float(np.mean(fold_losses))
                mlp_grid_records.append({
                    "params": {
                        "hidden": list(params["hidden"]),
                        "lr": float(params["lr"]),
                        "batch_size": int(params["batch_size"]),
                        "dropout": float(params["dropout"]),
                    },
                    "fold_val_loglosses": [float(x) for x in fold_losses],
                    "fold_best_epochs": [int(x) for x in fold_epochs],
                    "mean_val_logloss": mean_ll,
                })
                if mean_ll < best_mlp_score:
                    best_mlp_score = mean_ll
                    best_mlp_params = params
                    best_mlp_fold_losses = [float(x) for x in fold_losses]

            print(f"[D={dname} S={seed}] Best MLP params={best_mlp_params} cv_mean={best_mlp_score:.4f}")
            mlp_final = train_mlp_once(
                X_train=X_train,
                y_train=y_train,
                X_val=X_val,
                y_val=y_val,
                n_classes=n_classes,
                params=best_mlp_params,
                seed=seed,
                max_epochs=MLP_MAX_EPOCHS,
                patience=MLP_PATIENCE,
                verbose_prefix=f"    [D={dname} S={seed} FINAL]",
            )
            mlp_test_ll = float(log_loss(y_test, predict_mlp(mlp_final["model"], mlp_final["scaler"], X_test), labels=labels))

            cat_test_losses.append(cat_test_ll)
            mlp_test_losses.append(mlp_test_ll)
            cat_train_losses.append(cat_train_ll)
            mlp_train_losses.append(float(mlp_final["train_logloss"]))
            cat_best_epochs.append(cat_best_iter)
            mlp_best_epochs.append(int(mlp_final["best_epoch"]))

            dres["cv_logs"]["catboost"][str(seed)] = {
                "grid_results": cat_grid_records,
                "selected_params": best_cat_params,
                "selected_fold_val_loglosses": best_cat_fold_losses,
                "selected_cv_mean_logloss": float(best_cat_score),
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
                "selected_cv_mean_logloss": float(best_mlp_score),
            }
            dres["selected_hyperparameters"]["catboost"][str(seed)] = best_cat_params
            dres["selected_hyperparameters"]["mlp"][str(seed)] = {
                "hidden": list(best_mlp_params["hidden"]),
                "lr": float(best_mlp_params["lr"]),
                "batch_size": int(best_mlp_params["batch_size"]),
                "dropout": float(best_mlp_params["dropout"]),
            }
            dres["per_seed_train_logloss"]["catboost"][str(seed)] = float(cat_train_ll)
            dres["per_seed_train_logloss"]["mlp"][str(seed)] = float(mlp_final["train_logloss"])
            dres["per_seed_test_logloss"]["catboost"][str(seed)] = float(cat_test_ll)
            dres["per_seed_test_logloss"]["mlp"][str(seed)] = float(mlp_test_ll)

            print(
                f"[D={dname} S={seed}] done in {time.time()-seed_t:.1f}s | "
                f"Cat train/test={cat_train_ll:.4f}/{cat_test_ll:.4f} (best_iter={cat_best_iter}) | "
                f"MLP train/test={mlp_final['train_logloss']:.4f}/{mlp_test_ll:.4f} (best_epoch={mlp_final['best_epoch']})"
            )

            result["datasets"][dname] = dres
            write_json(result)

        cat_arr = np.array(cat_test_losses, dtype=float)
        mlp_arr = np.array(mlp_test_losses, dtype=float)
        diffs = mlp_arr - cat_arr

        t_stat, p_raw = stats.ttest_rel(mlp_arr, cat_arr)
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
            "paired_t_p_value_raw": float(p_raw),
            "catboost_better_on_mean": bool(np.mean(cat_arr) < np.mean(mlp_arr)),
        }

        cat_train_mean = float(np.mean(cat_train_losses))
        mlp_train_mean = float(np.mean(mlp_train_losses))
        cat_test_mean = float(np.mean(cat_test_losses))
        mlp_test_mean = float(np.mean(mlp_test_losses))

        result["sanity_checks"].extend([
            {
                "name": f"{dname}_catboost_train_better_than_baseline",
                "passes": bool(cat_train_mean < base_train),
                "catboost_train_mean_logloss": cat_train_mean,
                "baseline_train_logloss": base_train,
            },
            {
                "name": f"{dname}_mlp_train_better_than_baseline",
                "passes": bool(mlp_train_mean < base_train),
                "mlp_train_mean_logloss": mlp_train_mean,
                "baseline_train_logloss": base_train,
            },
            {
                "name": f"{dname}_catboost_test_better_than_baseline",
                "passes": bool(cat_test_mean < base_test),
                "catboost_test_mean_logloss": cat_test_mean,
                "baseline_test_logloss": base_test,
            },
            {
                "name": f"{dname}_mlp_test_better_than_baseline",
                "passes": bool(mlp_test_mean < base_test),
                "mlp_test_mean_logloss": mlp_test_mean,
                "baseline_test_logloss": base_test,
            },
            {
                "name": f"{dname}_both_models_reduce_train_logloss_with_margin",
                "passes": bool((base_train - cat_train_mean > 0.03) and (base_train - mlp_train_mean > 0.03)),
                "baseline_minus_catboost_train": float(base_train - cat_train_mean),
                "baseline_minus_mlp_train": float(base_train - mlp_train_mean),
                "required_margin": 0.03,
            },
        ])

        result["training_convergence"][dname] = {
            "catboost": {"max_epochs": CAT_MAX_ITERS, "patience": CAT_PATIENCE, "best_epochs": [int(x) for x in cat_best_epochs]},
            "mlp": {"max_epochs": MLP_MAX_EPOCHS, "patience": MLP_PATIENCE, "best_epochs": [int(x) for x in mlp_best_epochs]},
        }

        result["sanity_checks"].append({"name": f"{dname}_catboost_convergence_check", **convergence_check(cat_best_epochs, CAT_MAX_ITERS, CAT_PATIENCE)})
        result["sanity_checks"].append({"name": f"{dname}_mlp_convergence_check", **convergence_check(mlp_best_epochs, MLP_MAX_EPOCHS, MLP_PATIENCE)})

        result["datasets"][dname] = dres
        write_json(result)

    print("\n[Step 7/8] Statistical tests + final summary")
    dnames = list(result["datasets"].keys())
    per_dataset_tests = {}
    raw_ps = []
    pooled_cat, pooled_mlp = [], []

    for dname in dnames:
        dres = result["datasets"][dname]
        cat_arr = np.array([dres["per_seed_test_logloss"]["catboost"][str(s)] for s in SEEDS], dtype=float)
        mlp_arr = np.array([dres["per_seed_test_logloss"]["mlp"][str(s)] for s in SEEDS], dtype=float)
        pooled_cat.extend(list(cat_arr))
        pooled_mlp.extend(list(mlp_arr))
        t_stat, p_val = stats.ttest_rel(mlp_arr, cat_arr)
        per_dataset_tests[dname] = {
            "paired_t_statistic": float(t_stat),
            "p_value_raw": float(p_val),
            "mean_catboost_logloss": float(np.mean(cat_arr)),
            "std_catboost_logloss": float(np.std(cat_arr, ddof=1)) if len(cat_arr) > 1 else 0.0,
            "mean_mlp_logloss": float(np.mean(mlp_arr)),
            "std_mlp_logloss": float(np.std(mlp_arr, ddof=1)) if len(mlp_arr) > 1 else 0.0,
        }
        raw_ps.append(float(p_val))

    pooled_cat = np.array(pooled_cat, dtype=float)
    pooled_mlp = np.array(pooled_mlp, dtype=float)
    pooled_t, pooled_p = stats.ttest_rel(pooled_mlp, pooled_cat)
    raw_ps.append(float(pooled_p))

    m_tests = len(raw_ps)
    corr_ps = [min(1.0, p * m_tests) for p in raw_ps]
    for i, dname in enumerate(dnames):
        per_dataset_tests[dname]["p_value_bonferroni"] = float(corr_ps[i])
        per_dataset_tests[dname]["significant_0_05"] = bool(corr_ps[i] < 0.05)

    pooled_diff = pooled_mlp - pooled_cat
    pooled_mean_diff = float(np.mean(pooled_diff))
    pooled_sem = float(stats.sem(pooled_diff)) if len(pooled_diff) > 1 else 0.0
    if len(pooled_diff) > 1:
        ci_low, ci_high = stats.t.interval(0.95, df=len(pooled_diff)-1, loc=pooled_mean_diff, scale=pooled_sem)
        ci_low, ci_high = float(ci_low), float(ci_high)
    else:
        ci_low, ci_high = pooled_mean_diff, pooled_mean_diff

    pooled_sig = bool(corr_ps[-1] < 0.05)
    if pooled_sig and pooled_mean_diff > 0:
        verdict = "supported"
    elif pooled_sig and pooled_mean_diff < 0:
        verdict = "refuted"
    else:
        verdict = "inconclusive"

    result["statistical_test"] = {
        "test": "paired_t_test",
        "comparison": "MLP vs CatBoost test logloss (paired by seed)",
        "multiple_comparisons": {"method": "bonferroni", "n_comparisons": int(m_tests), "alpha": 0.05},
        "per_dataset": per_dataset_tests,
        "pooled": {
            "n_pairs": int(len(pooled_diff)),
            "paired_t_statistic": float(pooled_t),
            "p_value_raw": float(pooled_p),
            "p_value_bonferroni": float(corr_ps[-1]),
            "significant_0_05": pooled_sig,
            "mean_difference_mlp_minus_catboost": pooled_mean_diff,
            "difference_95ci": [ci_low, ci_high],
            "interpretation": "Positive difference means CatBoost has lower logloss.",
        },
    }

    cat_means = np.array([result["datasets"][d]["summary"]["catboost_mean_logloss"] for d in dnames], dtype=float)
    mlp_means = np.array([result["datasets"][d]["summary"]["mlp_mean_logloss"] for d in dnames], dtype=float)

    result["summary"] = {
        "n_datasets": int(len(dnames)),
        "datasets_evaluated": dnames,
        "mean_of_dataset_means_catboost": float(np.mean(cat_means)) if len(cat_means) else None,
        "std_of_dataset_means_catboost": float(np.std(cat_means, ddof=1)) if len(cat_means) > 1 else 0.0,
        "mean_of_dataset_means_mlp": float(np.mean(mlp_means)) if len(mlp_means) else None,
        "std_of_dataset_means_mlp": float(np.std(mlp_means, ddof=1)) if len(mlp_means) > 1 else 0.0,
        "catboost_better_on_dataset_count": int(np.sum(cat_means < mlp_means)) if len(cat_means) else 0,
        "mlp_better_on_dataset_count": int(np.sum(mlp_means < cat_means)) if len(cat_means) else 0,
        "hypothesis_verdict": verdict,
        "hypothesis_supported": bool(verdict == "supported"),
        "hypothesis_refuted": bool(verdict == "refuted"),
    }

    if verdict == "inconclusive":
        result["warnings"].append("Pooled result not significant after Bonferroni correction; hypothesis remains inconclusive for this setup.")

    conv_fail = [s for s in result["sanity_checks"] if s["name"].endswith("convergence_check") and (not s.get("passes", False))]
    if len(conv_fail) > 0:
        result["warnings"].append(f"Convergence checks failing: {len(conv_fail)}")

    result["runtime_seconds"] = float(time.time() - start)

    make_plot(result, result["warnings"])
    write_json(result)

    print("Final summary:")
    print(json.dumps(result["summary"], indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        tb = traceback.format_exc()
        fallback = {
            "dataset_used": "unknown (execution failed)",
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
