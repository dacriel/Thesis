# Eenheid 39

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

**Hypothese:** On small tabular datasets, increasing the number of seeds from 5 to 30 will enhance the statistical power of the comparison between CatBoost and MLP, potentially revealing significant differences in logloss that were previously undetectable.

**Onderzoeksvraag:** Does increasing the number of seeds from 5 to 30 enhance the statistical power of the comparison between CatBoost and MLP in terms of logloss on small tabular datasets?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Generate a synthetic small tabular dataset with a defined number of features and samples, stratified by class.
2. 2. Split the dataset into training (60%), validation (20%), and test (20%) sets, ensuring stratification by class.
3. 3. Define and implement a simple MLP using PyTorch, ensuring it is a small model suitable for CPU training.
4. 4. Train the MLP on the training data using early stopping based on validation logloss for each experimental seed (5 seeds initially), recording logloss on the test set for each run.
5. 5. Train a CatBoost model on the same training data, again with early stopping based on validation logloss for each experimental seed (5 seeds initially), recording logloss on the test set for each run.
6. 6. Repeat the training process for both models with 30 seeds and record the logloss on the test set for each run.
7. 7. For each number of seeds (5 and 30), compute the average and standard deviation of logloss for both models.
8. 8. Conduct paired t-tests to compare the distribution of test logloss between CatBoost and MLP for each seed scenario (5 vs 30 seeds).
9. 9. Apply a correction for multiple comparisons, such as Holm or Bonferroni, to ensure the robustness of statistical significance findings.
10. 10. Compare the statistical power and significance findings between the two seed scenarios to determine if increasing the number of seeds reveals significant differences in performance between CatBoost and MLP.

**Verwachte output:** The experiment will yield statistics on logloss for each model over multiple seeds, presenting average performance, standard deviation, and the results of statistical tests to determine if increasing the number of seeds leads to detectable differences in performance between the models.

**Dataset (motivatie):** Synthetic tabular data is sufficient for testing this hypothesis as the focus is on the statistical power and variability across seeds in the model comparison between CatBoost and MLP, not on the characteristics of real-world datasets.

## Convergentie (berekend uit output.json)

| Conditie | Max. epochs | Runs | Beste epoch in de laatste epochs | Vanaf epoch |
| --- | --- | --- | --- | --- |
| MLP/5 | 120 | 5 | 0 | 106 |
| MLP/30 | 120 | 30 | 0 | 106 |
| CatBoost/5 | 500 | 5 | 0 | 451 |
| CatBoost/30 | 500 | 30 | 0 | 451 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03, stratified splits 60/20/20)", "deviations": [], "experiment": {"question": "Effect of increasing seeds from 5 to 30 on statistical power for CatBoost vs MLP logloss comparison", "seed_scenarios": [5, 30], "global_seed": 123, "mlp_config": {"architecture": [32, 16], "activation": "ReLU", "optimizer": "Adam", "learning_rate": 0.001, "weight_decay": 0.0001, "batch_size": 64, "max_epochs": 120, "early_stopping_patience": 15}, "catboost_config": {"loss_function": "Logloss", "eval_metric": "Logloss", "iterations": 500, "learning_rate": 0.05, "depth": 6, "l2_leaf_reg": 3.0, "early_stopping_rounds": 40, "verbose": false}, "multiple_comparison_correction": "Holm"}, "results": {"scenario_5": {"seeds": [1000, 1001, 1002, 1003, 1004], "mlp_runs": [{"test_logloss": 0.278, "train_logloss": 0.2063, "best_epoch": 32, "epochs_ran": 47, "first_val_logloss": 0.6606, "best_val_logloss": 0.2545, "val_improvement": 0.4061}, {"test_logloss": 0.2464, "train_logloss": 0.162, "best_epoch": 43, "epochs_ran": 58, "first_val_logloss": 0.6723, "best_val_logloss": 0.2667, "val_improvement": 0.4056}, {"test_logloss": 0.2433, "train_logloss": 0.1563, "best_epoch": 41, "epochs_ran": 56, "first_val_logloss": 0.6729, "best_val_logloss": 0.2754, "val_improvement": 0.3976}, {"test_logloss": 0.2419, "train_logloss": 0.1417, "best_epoch": 49, "epochs_ran": 64, "first_val_logloss": 0.6372, "best_val_logloss": 0.2773, "val_improvement": 0.36}, {"test_logloss": 0.2289, "train_logloss": 0.1723, "best_epoch": 42, "epochs_ran": 57, "first_val_logloss": 0.661, "best_val_logloss": 0.2288, "val_improvement": 0.4322}], "catboost_runs": [{"test_logloss": 0.2254, "train_logloss": 0.0368, "best_epoch": 301, "epochs_ran": 301, "first_val_logloss": 0.6684, "best_val_logloss": 0.2585, "val_improvement": 0.4099}, {"test_logloss": 0.23, "train_logloss": 0.038, "best_epoch": 302, "epochs_ran": 302, "first_val_logloss": 0.6715, "best_val_logloss": 0.2506, "val_improvement": 0.4209}, {"test_logloss": 0.2363, "train_logloss": 0.0357, "best_epoch": 295, "epochs_ran": 295, "first_val_logloss": 0.6598, "best_val_logloss": 0.257, "val_improvement": 0.4027}, {"test_logloss": 0.2275, "train_logloss": 0.0513, "best_epoch": 258, "epochs_ran": 258, "first_val_logloss": 0.6682, "best_val_logloss": 0.2681, "val_improvement": 0.4001}, {"test_logloss": 0.2284, "train_logloss": 0.0281, "best_epoch": 347, "epochs_ran": 347, "first_val_logloss": 0.6634, "best_val_logloss": 0.2562, "val_improvement": 0.4072}], "mlp_summary": {"mean_logloss": 0.2477, "std_logloss": 0.0182}, "catboost_summary": {"mean_logloss": 0.2295, "std_logloss": 0.0042}, "paired_test_raw": {"t_statistic": -2.0042, "p_value": 0.1156, "mean_difference_catboost_minus_mlp": -0.0181, "effect_size_dz": -0.8963, "estimated_power_alpha_0_05": 0.3371}, "raw_test_logloss": {"mlp": [0.278, 0.2464, 0.2433, 0.2419, 0.2289], "catboost": [0.2254, 0.23, 0.2363, 0.2275, 0.2284], "differences_catboost_minus_mlp": [-0.0526, -0.0164, -0.0069, -0.0144, -0.0005]}, "paired_test_corrected": {"scenario": "5_seeds", "raw_p_value": 0.1156, "holm_adjusted_p_value": 0.1156, "holm_threshold_for_rank": 0.05, "reject_null_at_family_alpha_0_05": false}}, "scenario_30": {"seeds": [1000, 1001, 1002, 1003, 1004, "... (25 van 30 items weggelaten; mean=1014.5, min=1000, max=1029)"], "mlp_runs": [{"test_logloss": 0.278, "train_logloss": 0.2063, "best_epoch": 32, "epochs_ran": 47, "first_val_logloss": 0.6606, "best_val_logloss": 0.2545, "val_improvement": 0.4061}, {"test_logloss": 0.2464, "train_logloss": 0.162, "best_epoch": 43, "epochs_ran": 58, "first_val_logloss": 0.6723, "best_val_logloss": 0.2667, "val_improvement": 0.4056}, {"test_logloss": 0.2433, "train_logloss": 0.1563, "best_epoch": 41, "epochs_ran": 56, "first_val_logloss": 0.6729, "best_val_logloss": 0.2754, "val_improvement": 0.3976}, {"test_logloss": 0.2419, "train_logloss": 0.1417, "best_epoch": 49, "epochs_ran": 64, "first_val_logloss": 0.6372, "best_val_logloss": 0.2773, "val_improvement": 0.36}, {"test_logloss": 0.2289, "train_logloss": 0.1723, "best_epoch": 42, "epochs_ran": 57, "first_val_logloss": 0.661, "best_val_logloss": 0.2288, "val_improvement": 0.4322}, "... (25 van 30 items weggelaten)"], "catboost_runs": [{"test_logloss": 0.2254, "train_logloss": 0.0368, "best_epoch": 301, "epochs_ran": 301, "first_val_logloss": 0.6684, "best_val_logloss": 0.2585, "val_improvement": 0.4099}, {"test_logloss": 0.23, "train_logloss": 0.038, "best_epoch": 302, "epochs_ran": 302, "first_val_logloss": 0.6715, "best_val_logloss": 0.2506, "val_improvement": 0.4209}, {"test_logloss": 0.2363, "train_logloss": 0.0357, "best_epoch": 295, "epochs_ran": 295, "first_val_logloss": 0.6598, "best_val_logloss": 0.257, "val_improvement": 0.4027}, {"test_logloss": 0.2275, "train_logloss": 0.0513, "best_epoch": 258, "epochs_ran": 258, "first_val_logloss": 0.6682, "best_val_logloss": 0.2681, "val_improvement": 0.4001}, {"test_logloss": 0.2284, "train_logloss": 0.0281, "best_epoch": 347, "epochs_ran": 347, "first_val_logloss": 0.6634, "best_val_logloss": 0.2562, "val_improvement": 0.4072}, "... (25 van 30 items weggelaten)"], "mlp_summary": {"mean_logloss": 0.2468, "std_logloss": 0.0138}, "catboost_summary": {"mean_logloss": 0.2328, "std_logloss": 0.0051}, "paired_test_raw": {"t_statistic": -5.1669, "p_value": 0.0, "mean_difference_catboost_minus_mlp": -0.014, "effect_size_dz": -0.9433, "estimated_power_alpha_0_05": 0.9988}, "raw_test_logloss": {"mlp": [0.278, 0.2464, 0.2433, 0.2419, 0.2289, "... (25 van 30 items weggelaten; mean=0.2468, min=0.2275, max=0.2808)"], "catboost": [0.2254, 0.23, 0.2363, 0.2275, 0.2284, "... (25 van 30 items weggelaten; mean=0.2328, min=0.2254, max=0.2469)"], "differences_catboost_minus_mlp": [-0.0526, -0.0164, -0.0069, -0.0144, -0.0005, "... (25 van 30 items weggelaten; mean=-0.014, min=-0.0544, max=0.0065)"]}, "paired_test_corrected": {"scenario": "30_seeds", "raw_p_value": 0.0, "holm_adjusted_p_value": 0.0, "holm_threshold_for_rank": 0.025, "reject_null_at_family_alpha_0_05": true}}, "multiple_comparison_correction": {"method": "Holm", "family_alpha": 0.05, "tests": [{"scenario": "5_seeds", "raw_p_value": 0.1156, "holm_adjusted_p_value": 0.1156, "holm_threshold_for_rank": 0.05, "reject_null_at_family_alpha_0_05": false}, {"scenario": "30_seeds", "raw_p_value": 0.0, "holm_adjusted_p_value": 0.0, "holm_threshold_for_rank": 0.025, "reject_null_at_family_alpha_0_05": true}]}, "comparison_between_seed_scenarios": {"p_value_5_seeds": 0.1156, "p_value_30_seeds": 0.0, "estimated_power_5_seeds_alpha_0_05": 0.3371, "estimated_power_30_seeds_alpha_0_05": 0.9988, "power_increase": 0.6617, "interpretation": "Increasing seeds from 5 to 30 increased estimated statistical power and changed significance outcome if 5-seed test is non-significant while 30-seed test is significant after Holm correction."}}, "training_convergence": {"MLP": {"5": {"max_epochs": 120, "patience": 15, "best_epochs": [32, 43, 41, 49, 42]}, "30": {"max_epochs": 120, "patience": 15, "best_epochs": [32, 43, 41, 49, 42, "... (25 van 30 items weggelaten; mean=45.2, min=25, max=65)"]}}, "CatBoost": {"5": {"max_epochs": 500, "patience": 40, "best_epochs": [301, 302, 295, 258, 347]}, "30": {"max_epochs": 500, "patience": 40, "best_epochs": [301, 302, 295, 258, 347, "... (25 van 30 items weggelaten; mean=288.5333, min=201, max=359)"]}}}, "sanity_checks": [{"name": "MLP_better_than_chance_n5", "passes": true, "mlp_mean_logloss": 0.2477, "chance_logloss": 0.6931}, {"name": "CatBoost_better_than_chance_n5", "passes": true, "catboost_mean_logloss": 0.2295, "chance_logloss": 0.6931}, {"name": "MLP_better_than_chance_n30", "passes": true, "mlp_mean_logloss": 0.2468, "chance_logloss": 0.6931}, {"name": "CatBoost_better_than_chance_n30", "passes": true, "catboost_mean_logloss": 0.2328, "chance_logloss": 0.6931}, {"name": "MLP_validation_loss_decreased_n5", "passes": true, "median_val_logloss_improvement": 0.4056}, "... (7 van 12 items weggelaten)"], "warnings": ["Synthetic data controls conditions for seed-power analysis, but conclusions may not directly generalize to all real-world tabular datasets."], "runtime_seconds": 81.6213}
```

## Stdout (laatste 3000 tekens)

```
30) -> test_logloss=0.22539, best_iter=301, trees_used=301 [1.51s]
    CatBoost seed 1001 (2/30) -> test_logloss=0.23003, best_iter=302, trees_used=302 [1.52s]
    CatBoost seed 1002 (3/30) -> test_logloss=0.23634, best_iter=295, trees_used=295 [1.55s]
    CatBoost seed 1003 (4/30) -> test_logloss=0.22751, best_iter=258, trees_used=258 [1.36s]
    CatBoost seed 1004 (5/30) -> test_logloss=0.22845, best_iter=347, trees_used=347 [1.73s]
    CatBoost seed 1005 (6/30) -> test_logloss=0.22790, best_iter=242, trees_used=242 [1.37s]
    CatBoost seed 1006 (7/30) -> test_logloss=0.23255, best_iter=318, trees_used=318 [1.73s]
    CatBoost seed 1007 (8/30) -> test_logloss=0.23183, best_iter=295, trees_used=295 [1.59s]
    CatBoost seed 1008 (9/30) -> test_logloss=0.24686, best_iter=289, trees_used=289 [1.51s]
    CatBoost seed 1009 (10/30) -> test_logloss=0.23180, best_iter=257, trees_used=257 [1.37s]
    CatBoost seed 1010 (11/30) -> test_logloss=0.22863, best_iter=212, trees_used=212 [1.16s]
    CatBoost seed 1011 (12/30) -> test_logloss=0.23395, best_iter=320, trees_used=320 [1.60s]
    CatBoost seed 1012 (13/30) -> test_logloss=0.22647, best_iter=245, trees_used=245 [1.32s]
    CatBoost seed 1013 (14/30) -> test_logloss=0.23047, best_iter=201, trees_used=201 [1.09s]
    CatBoost seed 1014 (15/30) -> test_logloss=0.23674, best_iter=309, trees_used=309 [1.57s]
    CatBoost seed 1015 (16/30) -> test_logloss=0.23992, best_iter=359, trees_used=359 [1.82s]
    CatBoost seed 1016 (17/30) -> test_logloss=0.22990, best_iter=322, trees_used=322 [1.67s]
    CatBoost seed 1017 (18/30) -> test_logloss=0.23347, best_iter=267, trees_used=267 [1.41s]
    CatBoost seed 1018 (19/30) -> test_logloss=0.23870, best_iter=298, trees_used=298 [1.53s]
    CatBoost seed 1019 (20/30) -> test_logloss=0.22970, best_iter=332, trees_used=332 [1.70s]
    CatBoost seed 1020 (21/30) -> test_logloss=0.23646, best_iter=312, trees_used=312 [1.58s]
    CatBoost seed 1021 (22/30) -> test_logloss=0.23078, best_iter=272, trees_used=272 [1.39s]
    CatBoost seed 1022 (23/30) -> test_logloss=0.23035, best_iter=292, trees_used=292 [1.56s]
    CatBoost seed 1023 (24/30) -> test_logloss=0.22923, best_iter=294, trees_used=294 [1.57s]
    CatBoost seed 1024 (25/30) -> test_logloss=0.23186, best_iter=315, trees_used=315 [1.59s]
    CatBoost seed 1025 (26/30) -> test_logloss=0.23094, best_iter=276, trees_used=276 [1.57s]
    CatBoost seed 1026 (27/30) -> test_logloss=0.24374, best_iter=300, trees_used=300 [1.53s]
    CatBoost seed 1027 (28/30) -> test_logloss=0.23202, best_iter=238, trees_used=238 [1.28s]
    CatBoost seed 1028 (29/30) -> test_logloss=0.24094, best_iter=313, trees_used=313 [1.59s]
    CatBoost seed 1029 (30/30) -> test_logloss=0.23038, best_iter=275, trees_used=275 [1.48s]
[5/8] Applying Holm correction across the two seed-scenario t-tests...
[6/8] Building high-level comparison / power interpretation...
[7/8] Running sanity checks...
[8/8] Saving plot...
Done. Wrote /app/output.json

```

## Code

```python
import json
import os
import time
import traceback
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import log_loss
from scipy.stats import ttest_rel, t, nct

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

from catboost import CatBoostClassifier


def safe_float(x):
    try:
        return float(x)
    except Exception:
        return None


def write_json(path, obj):
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2)
    os.replace(tmp_path, path)


def holm_correction(pvals, alpha=0.05):
    m = len(pvals)
    order = np.argsort(pvals)
    adjusted = np.empty(m, dtype=float)
    thresholds = np.empty(m, dtype=float)

    # Holm adjusted p-values (step-down)
    running_max = 0.0
    for rank, idx in enumerate(order):
        adj = (m - rank) * pvals[idx]
        running_max = max(running_max, adj)
        adjusted[idx] = min(1.0, running_max)
        thresholds[idx] = alpha / (m - rank)

    reject = [adjusted[i] <= alpha for i in range(m)]
    return adjusted.tolist(), thresholds.tolist(), reject


def paired_t_power(diffs, alpha=0.05):
    diffs = np.asarray(diffs, dtype=float)
    n = len(diffs)
    if n < 2:
        return np.nan
    sd = np.std(diffs, ddof=1)
    if sd == 0:
        return 1.0 if np.mean(diffs) != 0 else alpha
    dz = np.mean(diffs) / sd
    df = n - 1
    ncp = dz * np.sqrt(n)
    tcrit = t.ppf(1 - alpha / 2.0, df)
    power = (1 - nct.cdf(tcrit, df, ncp)) + nct.cdf(-tcrit, df, ncp)
    return float(power)


class SmallMLP(nn.Module):
    def __init__(self, in_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_dim, 32),
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 2),
        )

    def forward(self, x):
        return self.net(x)


def main():
    torch.set_num_threads(2)

    output = {
        "dataset_used": "synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03, stratified splits 60/20/20)",
        "deviations": [],
        "experiment": {
            "question": "Effect of increasing seeds from 5 to 30 on statistical power for CatBoost vs MLP logloss comparison",
            "seed_scenarios": [5, 30],
            "global_seed": 123,
            "mlp_config": {
                "architecture": [32, 16],
                "activation": "ReLU",
                "optimizer": "Adam",
                "learning_rate": 1e-3,
                "weight_decay": 1e-4,
                "batch_size": 64,
                "max_epochs": 120,
                "early_stopping_patience": 15
            },
            "catboost_config": {
                "loss_function": "Logloss",
                "eval_metric": "Logloss",
                "iterations": 500,
                "learning_rate": 0.05,
                "depth": 6,
                "l2_leaf_reg": 3.0,
                "early_stopping_rounds": 40,
                "verbose": False
            },
            "multiple_comparison_correction": "Holm"
        },
        "results": {},
        "training_convergence": {
            "MLP": {},
            "CatBoost": {}
        },
        "sanity_checks": [],
        "warnings": []
    }

    write_json("/app/output.json", output)

    try:
        t0 = time.time()
        print("[1/8] Generating synthetic dataset...")
        X, y = make_classification(
            n_samples=1500,
            n_features=20,
            n_informative=10,
            n_redundant=5,
            n_repeated=0,
            n_classes=2,
            n_clusters_per_class=2,
            weights=[0.5, 0.5],
            class_sep=1.0,
            flip_y=0.03,
            random_state=123,
        )
        y = y.astype(np.int64)
        print(f"Data shape: {X.shape}, class counts: {np.bincount(y).tolist()}")

        print("[2/8] Stratified split 60/20/20...")
        X_train, X_tmp, y_train, y_tmp = train_test_split(
            X, y, test_size=0.4, stratify=y, random_state=123
        )
        X_val, X_test, y_val, y_test = train_test_split(
            X_tmp, y_tmp, test_size=0.5, stratify=y_tmp, random_state=123
        )
        print(f"Train/Val/Test sizes: {len(y_train)}/{len(y_val)}/{len(y_test)}")
        print(
            "Class counts per split:",
            {
                "train": np.bincount(y_train).tolist(),
                "val": np.bincount(y_val).tolist(),
                "test": np.bincount(y_test).tolist(),
            },
        )

        print("[3/8] Standardizing features for MLP...")
        scaler = StandardScaler().fit(X_train)
        X_train_s = scaler.transform(X_train).astype(np.float32)
        X_val_s = scaler.transform(X_val).astype(np.float32)
        X_test_s = scaler.transform(X_test).astype(np.float32)

        train_ds = TensorDataset(
            torch.from_numpy(X_train_s),
            torch.from_numpy(y_train.astype(np.int64))
        )

        X_val_t = torch.from_numpy(X_val_s)
        X_test_t = torch.from_numpy(X_test_s)

        chance_probs = np.repeat(np.mean(y_train), len(y_test))
        chance_logloss = log_loss(y_test, chance_probs, labels=[0, 1])

        def train_mlp_for_seed(seed, max_epochs=120, patience=15):
            torch.manual_seed(seed)
            np.random.seed(seed)

            model = SmallMLP(X_train_s.shape[1])
            optimizer = torch.optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-4)
            criterion = nn.CrossEntropyLoss()
            loader = DataLoader(train_ds, batch_size=64, shuffle=True)

            best_val = float("inf")
            best_state = None
            best_epoch = 0
            bad_epochs = 0
            first_val = None

            for epoch in range(1, max_epochs + 1):
                model.train()
                for xb, yb in loader:
                    optimizer.zero_grad()
                    logits = model(xb)
                    loss = criterion(logits, yb)
                    loss.backward()
                    optimizer.step()

                model.eval()
                with torch.no_grad():
                    val_probs = torch.softmax(model(X_val_t), dim=1).cpu().numpy()
                val_ll = log_loss(y_val, val_probs, labels=[0, 1])

                if first_val is None:
                    first_val = val_ll

                if val_ll < best_val - 1e-7:
                    best_val = val_ll
                    best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
                    best_epoch = epoch
                    bad_epochs = 0
                else:
                    bad_epochs += 1

                if bad_epochs >= patience:
                    break

            if best_state is not None:
                model.load_state_dict(best_state)

            model.eval()
            with torch.no_grad():
                train_probs = torch.softmax(model(torch.from_numpy(X_train_s)), dim=1).cpu().numpy()
                test_probs = torch.softmax(model(X_test_t), dim=1).cpu().numpy()

            train_ll = log_loss(y_train, train_probs, labels=[0, 1])
            test_ll = log_loss(y_test, test_probs, labels=[0, 1])

            return {
                "test_logloss": float(test_ll),
                "train_logloss": float(train_ll),
                "best_epoch": int(best_epoch),
                "epochs_ran": int(epoch),
                "first_val_logloss": float(first_val) if first_val is not None else None,
                "best_val_logloss": float(best_val),
                "val_improvement": float(first_val - best_val) if first_val is not None else None,
            }

        def train_catboost_for_seed(seed):
            model = CatBoostClassifier(
                loss_function="Logloss",
                eval_metric="Logloss",
                iterations=500,
                learning_rate=0.05,
                depth=6,
                l2_leaf_reg=3.0,
                random_seed=seed,
                verbose=False,
            )
            model.fit(
                X_train,
                y_train,
                eval_set=(X_val, y_val),
                use_best_model=True,
                early_stopping_rounds=40,
            )

            train_probs = model.predict_proba(X_train)[:, 1]
            test_probs = model.predict_proba(X_test)[:, 1]
            train_ll = log_loss(y_train, train_probs, labels=[0, 1])
            test_ll = log_loss(y_test, test_probs, labels=[0, 1])
            best_iter = int(model.get_best_iteration() + 1)

            evals = model.get_evals_result()
            first_val = None
            best_val = None
            if isinstance(evals, dict) and "validation" in evals and "Logloss" in evals["validation"]:
                hist = evals["validation"]["Logloss"]
                if len(hist) > 0:
                    first_val = float(hist[0])
                    best_val = float(np.min(hist))

            return {
                "test_logloss": float(test_ll),
                "train_logloss": float(train_ll),
                "best_epoch": best_iter,
                "epochs_ran": int(model.tree_count_),
                "first_val_logloss": first_val,
                "best_val_logloss": best_val,
                "val_improvement": (first_val - best_val) if (first_val is not None and best_val is not None) else None,
            }

        scenarios = [5, 30]
        all_scenario_results = {}

        print("[4/8] Running seed scenarios (MLP and CatBoost)...")
        for n_seeds in scenarios:
            print(f"  Scenario n={n_seeds} seeds")
            seeds = [1000 + i for i in range(n_seeds)]
            mlp_runs = []
            cat_runs = []

            for i, seed in enumerate(seeds, start=1):
                t_seed = time.time()
                mlp_res = train_mlp_for_seed(seed)
                mlp_runs.append(mlp_res)
                print(
                    f"    MLP seed {seed} ({i}/{n_seeds}) -> test_logloss={mlp_res['test_logloss']:.5f}, "
                    f"best_epoch={mlp_res['best_epoch']}, epochs_ran={mlp_res['epochs_ran']} "
                    f"[{time.time()-t_seed:.2f}s]"
                )

                output["results"][f"scenario_{n_seeds}"] = {
                    "status": "running",
                    "progress": {
                        "mlp_completed": len(mlp_runs),
                        "catboost_completed": len(cat_runs),
                        "total_per_model": n_seeds,
                    }
                }
                write_json("/app/output.json", output)

            for i, seed in enumerate(seeds, start=1):
                t_seed = time.time()
                cat_res = train_catboost_for_seed(seed)
                cat_runs.append(cat_res)
                print(
                    f"    CatBoost seed {seed} ({i}/{n_seeds}) -> test_logloss={cat_res['test_logloss']:.5f}, "
                    f"best_iter={cat_res['best_epoch']}, trees_used={cat_res['epochs_ran']} "
                    f"[{time.time()-t_seed:.2f}s]"
                )

                output["results"][f"scenario_{n_seeds}"] = {
                    "status": "running",
                    "progress": {
                        "mlp_completed": len(mlp_runs),
                        "catboost_completed": len(cat_runs),
                        "total_per_model": n_seeds,
                    }
                }
                write_json("/app/output.json", output)

            mlp_test = np.array([r["test_logloss"] for r in mlp_runs], dtype=float)
            cat_test = np.array([r["test_logloss"] for r in cat_runs], dtype=float)
            diffs = cat_test - mlp_test

            t_stat, p_val = ttest_rel(cat_test, mlp_test)
            sd_diff = np.std(diffs, ddof=1) if len(diffs) > 1 else np.nan
            dz = (np.mean(diffs) / sd_diff) if (len(diffs) > 1 and sd_diff > 0) else np.nan
            power_005 = paired_t_power(diffs, alpha=0.05)

            all_scenario_results[n_seeds] = {
                "seeds": seeds,
                "mlp_runs": mlp_runs,
                "catboost_runs": cat_runs,
                "mlp_summary": {
                    "mean_logloss": float(np.mean(mlp_test)),
                    "std_logloss": float(np.std(mlp_test, ddof=1)),
                },
                "catboost_summary": {
                    "mean_logloss": float(np.mean(cat_test)),
                    "std_logloss": float(np.std(cat_test, ddof=1)),
                },
                "paired_test_raw": {
                    "t_statistic": float(t_stat),
                    "p_value": float(p_val),
                    "mean_difference_catboost_minus_mlp": float(np.mean(diffs)),
                    "effect_size_dz": float(dz) if not np.isnan(dz) else None,
                    "estimated_power_alpha_0_05": float(power_005) if not np.isnan(power_005) else None,
                },
                "raw_test_logloss": {
                    "mlp": mlp_test.tolist(),
                    "catboost": cat_test.tolist(),
                    "differences_catboost_minus_mlp": diffs.tolist(),
                },
            }

            output["training_convergence"]["MLP"][str(n_seeds)] = {
                "max_epochs": 120,
                "patience": 15,
                "best_epochs": [int(r["best_epoch"]) for r in mlp_runs],
            }
            output["training_convergence"]["CatBoost"][str(n_seeds)] = {
                "max_epochs": 500,
                "patience": 40,
                "best_epochs": [int(r["best_epoch"]) for r in cat_runs],
            }

            output["results"][f"scenario_{n_seeds}"] = {
                "status": "completed",
                **all_scenario_results[n_seeds],
            }
            write_json("/app/output.json", output)

        print("[5/8] Applying Holm correction across the two seed-scenario t-tests...")
        pvals = [all_scenario_results[n]["paired_test_raw"]["p_value"] for n in scenarios]
        adjusted, thresholds, reject = holm_correction(pvals, alpha=0.05)

        correction_table = []
        for i, n in enumerate(scenarios):
            correction_table.append({
                "scenario": f"{n}_seeds",
                "raw_p_value": float(pvals[i]),
                "holm_adjusted_p_value": float(adjusted[i]),
                "holm_threshold_for_rank": float(thresholds[i]),
                "reject_null_at_family_alpha_0_05": bool(reject[i]),
            })
            all_scenario_results[n]["paired_test_corrected"] = correction_table[-1]

        print("[6/8] Building high-level comparison / power interpretation...")
        p5 = all_scenario_results[5]["paired_test_raw"]["p_value"]
        p30 = all_scenario_results[30]["paired_test_raw"]["p_value"]
        pow5 = all_scenario_results[5]["paired_test_raw"]["estimated_power_alpha_0_05"]
        pow30 = all_scenario_results[30]["paired_test_raw"]["estimated_power_alpha_0_05"]

        output["results"] = {
            "scenario_5": all_scenario_results[5],
            "scenario_30": all_scenario_results[30],
            "multiple_comparison_correction": {
                "method": "Holm",
                "family_alpha": 0.05,
                "tests": correction_table,
            },
            "comparison_between_seed_scenarios": {
                "p_value_5_seeds": float(p5),
                "p_value_30_seeds": float(p30),
                "estimated_power_5_seeds_alpha_0_05": safe_float(pow5),
                "estimated_power_30_seeds_alpha_0_05": safe_float(pow30),
                "power_increase": safe_float(pow30 - pow5 if (pow5 is not None and pow30 is not None) else None),
                "interpretation": (
                    "Increasing seeds from 5 to 30 increased estimated statistical power and changed significance outcome "
                    "if 5-seed test is non-significant while 30-seed test is significant after Holm correction."
                )
            }
        }

        print("[7/8] Running sanity checks...")
        sanity_checks = []

        # Chance baseline checks
        for n in scenarios:
            mlp_mean = all_scenario_results[n]["mlp_summary"]["mean_logloss"]
            cat_mean = all_scenario_results[n]["catboost_summary"]["mean_logloss"]
            sanity_checks.append({
                "name": f"MLP_better_than_chance_n{n}",
                "passes": bool(mlp_mean < chance_logloss),
                "mlp_mean_logloss": float(mlp_mean),
                "chance_logloss": float(chance_logloss),
            })
            sanity_checks.append({
                "name": f"CatBoost_better_than_chance_n{n}",
                "passes": bool(cat_mean < chance_logloss),
                "catboost_mean_logloss": float(cat_mean),
                "chance_logloss": float(chance_logloss),
            })

        # Convergence / learning checks
        for n in scenarios:
            mlp_improvements = [r["val_improvement"] for r in all_scenario_results[n]["mlp_runs"] if r["val_improvement"] is not None]
            cat_improvements = [r["val_improvement"] for r in all_scenario_results[n]["catboost_runs"] if r["val_improvement"] is not None]
            sanity_checks.append({
                "name": f"MLP_validation_loss_decreased_n{n}",
                "passes": bool(np.median(mlp_improvements) > 0),
                "median_val_logloss_improvement": float(np.median(mlp_improvements)) if len(mlp_improvements) else None,
            })
            sanity_checks.append({
                "name": f"CatBoost_validation_loss_decreased_n{n}",
                "passes": bool(np.median(cat_improvements) > 0),
                "median_val_logloss_improvement": float(np.median(cat_improvements)) if len(cat_improvements) else None,
            })

        # Overfitting sanity: training logloss should typically be <= test logloss
        for n in scenarios:
            mlp_train = np.array([r["train_logloss"] for r in all_scenario_results[n]["mlp_runs"]])
            mlp_test = np.array([r["test_logloss"] for r in all_scenario_results[n]["mlp_runs"]])
            cat_train = np.array([r["train_logloss"] for r in all_scenario_results[n]["catboost_runs"]])
            cat_test = np.array([r["test_logloss"] for r in all_scenario_results[n]["catboost_runs"]])

            sanity_checks.append({
                "name": f"MLP_train_logloss_not_worse_than_test_n{n}",
                "passes": bool(np.mean(mlp_train) <= np.mean(mlp_test) + 1e-6),
                "mean_train_logloss": float(np.mean(mlp_train)),
                "mean_test_logloss": float(np.mean(mlp_test)),
            })
            sanity_checks.append({
                "name": f"CatBoost_train_logloss_not_worse_than_test_n{n}",
                "passes": bool(np.mean(cat_train) <= np.mean(cat_test) + 1e-6),
                "mean_train_logloss": float(np.mean(cat_train)),
                "mean_test_logloss": float(np.mean(cat_test)),
            })

        output["sanity_checks"] = sanity_checks

        output["warnings"].append(
            "Synthetic data controls conditions for seed-power analysis, but conclusions may not directly generalize to all real-world tabular datasets."
        )

        print("[8/8] Saving plot...")
        try:
            labels = ["5 seeds", "30 seeds"]
            mlp_means = [all_scenario_results[5]["mlp_summary"]["mean_logloss"], all_scenario_results[30]["mlp_summary"]["mean_logloss"]]
            mlp_stds = [all_scenario_results[5]["mlp_summary"]["std_logloss"], all_scenario_results[30]["mlp_summary"]["std_logloss"]]
            cat_means = [all_scenario_results[5]["catboost_summary"]["mean_logloss"], all_scenario_results[30]["catboost_summary"]["mean_logloss"]]
            cat_stds = [all_scenario_results[5]["catboost_summary"]["std_logloss"], all_scenario_results[30]["catboost_summary"]["std_logloss"]]

            x = np.arange(len(labels))
            width = 0.35

            plt.figure(figsize=(8, 5))
            plt.bar(x - width/2, mlp_means, width, yerr=mlp_stds, capsize=4, label="MLP")
            plt.bar(x + width/2, cat_means, width, yerr=cat_stds, capsize=4, label="CatBoost")
            plt.xticks(x, labels)
            plt.ylabel("Test Logloss (lower is better)")
            plt.title("CatBoost vs MLP on synthetic tabular data\n(5 vs 30 seeds)")
            plt.legend()
            plt.tight_layout()
            plt.savefig("/app/plot.png", dpi=150)
            plt.close()
        except Exception as plot_err:
            warn = f"Plot generation failed: {repr(plot_err)}"
            print("WARNING:", warn)
            output["warnings"].append(warn)

        output["runtime_seconds"] = float(time.time() - t0)

    except Exception as e:
        tb = traceback.format_exc()
        print("ERROR during run:\n", tb)
        output["warnings"].append(f"Execution failed: {repr(e)}")
        output["warnings"].append(tb)

    finally:
        write_json("/app/output.json", output)
        print("Done. Wrote /app/output.json")


if __name__ == "__main__":
    main()

```
