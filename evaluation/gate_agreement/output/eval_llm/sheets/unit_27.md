# Eenheid 27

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

**Hypothese:** A hybrid model using Neural Oblivious Decision Ensembles (NODE) will outperform CatBoost and MLPs in accuracy with optimized settings on small tabular datasets.

**Onderzoeksvraag:** Will a hybrid model using Neural Oblivious Decision Ensembles (NODE) outperform CatBoost and MLPs in accuracy with optimized settings on small tabular datasets?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Load the synthetic dataset using sklearn.make_classification with parameters: n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, and flip_y=0.03.
2. 2. Split the dataset into training (60%), validation (20%), and test (20%) sets, ensuring each split is stratified by class.
3. 3. Implement a small MLP using PyTorch with the given architecture: [32, 16], activation: 'ReLU', optimizer: 'Adam', learning_rate: 0.001, and weight_decay: 0.0001.
4. 4. Train the MLP on the training set with early stopping based on validation logloss (patience 15, max epochs 120), using each seed scenario (5, 30) and recording the test logloss.
5. 5. Train a CatBoost model with the given settings: 500 iterations, learning_rate: 0.05, depth: 6, l2_leaf_reg: 3.0, with early stopping rounds: 40, repeating for each seed scenario (5, 30) and recording the test logloss.
6. 6. Implement the NODE model and tune for the dataset using equivalent settings: learning rate, patience for early stopping based on validation logloss, and repeat for each seed scenario (5, 30) while recording the test logloss.
7. 7. Compute average logloss and standard deviation for each model (CatBoost, MLP, NODE) across all seed scenarios.
8. 8. Conduct pairwise statistical comparisons of test logloss using paired t-tests among CatBoost, MLP, and NODE, applying a Holm correction for multiple comparisons.
9. 9. Validate whether NODE surpasses both CatBoost and MLP in average accuracy with statistical significance at alpha=0.05.

**Verwachte output:** A comprehensive comparison of test logloss for NODE versus CatBoost and MLP across seed scenarios, indicating if NODE significantly outperforms the others. Statistical significance validated through paired t-tests with Holm correction.

**Dataset (motivatie):** The hypothesis is focused on model performance on small tabular datasets, for which synthetically generated data provide well-controlled conditions to assess model differences without external complexity. Using sklearn's make_classification ensures reproducibility and control over dataset characteristics.

## Convergentie (berekend uit output.json)

| Conditie | Max. epochs | Runs | Beste epoch in de laatste epochs | Vanaf epoch |
| --- | --- | --- | --- | --- |
| MLP/5 | 120 | 5 | 0 | 106 |
| MLP/30 | 120 | 30 | 0 | 106 |
| CatBoost/5 | 500 | 5 | 0 | 451 |
| CatBoost/30 | 500 | 30 | 0 | 451 |
| NODE/5 | 120 | 5 | 0 | 101 |
| NODE/30 | 120 | 30 | 0 | 106 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03)", "deviations": [], "experiment": {"topic": "Gradient-boosted trees versus neural networks on small tabular datasets", "global_seed": 123, "seed_scenarios": {"5": [1000, "... (4 van 5 items weggelaten; mean=1002.0, min=1000, max=1004)"], "30": [2000, "... (29 van 30 items weggelaten; mean=2014.5, min=2000, max=2029)"]}, "mlp_config": {"architecture": [32, 16], "activation": "ReLU", "optimizer": "Adam", "learning_rate": 0.001, "weight_decay": 0.0, "batch_size": 64, "max_epochs": 120, "early_stopping_patience": 15}, "catboost_config": {"iterations": 500, "learning_rate": 0.05, "depth": 6, "l2_leaf_reg": 3.0, "early_stopping_rounds": 40}, "node_implementation": {"source": "pytorch_tabular.models.node.architecture_blocks.DenseODSTBlock + entmax15/entmoid15", "node_architecture": {"num_trees": 32, "num_layers": 1, "depth": 4, "tree_dim": 5, "input_dropout": 0.0}, "head": "NODE subset head: take first 2 channels and mean across tree dimension"}, "node_tuning_search_space": {"learning_rates": [0.001, "... (2 van 3 items weggelaten; mean=0.005, min=0.001, max=0.01)"], "patience_values": [10, "... (2 van 3 items weggelaten; mean=15.0, min=10, max=20)"], "fixed_weight_decay": 0.0, "fixed_batch_size": 64, "fixed_max_epochs": 120}, "multiple_comparison_correction": "Holm", "primary_metric": "test_logloss"}, "results": {"seed_overlap_check": {"scenario_5_n": 5, "scenario_30_n": 30, "overlap_count": 0}, "scenario_5": {"status": "completed", "seeds": [1000, "... (4 van 5 items weggelaten; mean=1002.0, min=1000, max=1004)"], "node_tuning": {"tuning_seeds": [1000, "... (4 van 5 items weggelaten; mean=1002.0, min=1000, max=1004)"], "best_config": {"lr": 0.01, "patience": 20, "weight_decay": 0.0, "batch_size": 64, "max_epochs": 120, "num_trees": 32, "num_layers": 1, "depth": 4, "tree_dim": 5, "input_dropout": 0.0}, "best_mean_validation_logloss": 0.239, "all_configs": [{"lr": 0.001, "patience": 10, "weight_decay": 0.0, "batch_size": 64, "max_epochs": 120, "num_trees": 32, "num_layers": 1, "depth": 4, "tree_dim": 5, "input_dropout": 0.0, "tuning_seeds": [1000, "... (4 van 5 items weggelaten; mean=1002.0, min=1000, max=1004)"], "mean_best_val_logloss": 0.329, "std_best_val_logloss": 0.003, "mean_best_epoch": 120.0, "runtime_seconds": 27.916}, "... (8 van 9 items weggelaten)"]}, "mlp_runs": [{"test_logloss": 0.248, "train_logloss": 0.118, "test_accuracy": 0.893, "train_accuracy": 0.962, "best_epoch": 71, "epochs_ran": 86, "first_val_logloss": 0.662, "best_val_logloss": 0.215, "val_improvement": 0.447, "runtime_seconds": 1.165}, "... (4 van 5 items weggelaten)"], "catboost_runs": [{"test_logloss": 0.225, "train_logloss": 0.037, "test_accuracy": 0.907, "train_accuracy": 1.0, "best_epoch": 301, "epochs_ran": 301, "first_val_logloss": 0.668, "best_val_logloss": 0.259, "val_improvement": 0.41, "runtime_seconds": 1.583}, "... (4 van 5 items weggelaten)"], "node_runs": [{"test_logloss": 0.226, "train_logloss": 0.135, "test_accuracy": 0.93, "train_accuracy": 0.974, "best_epoch": 71, "epochs_ran": 91, "first_val_logloss": 0.658, "best_val_logloss": 0.229, "val_improvement": 0.43, "runtime_seconds": 3.836}, "... (4 van 5 items weggelaten)"], "mlp_summary": {"mean_logloss": 0.253, "std_logloss": 0.011, "mean_accuracy": 0.9, "std_accuracy": 0.01, "mean_train_logloss": 0.158}, "catboost_summary": {"mean_logloss": 0.23, "std_logloss": 0.004, "mean_accuracy": 0.911, "std_accuracy": 0.004, "mean_train_logloss": 0.038}, "node_summary": {"mean_logloss": 0.227, "std_logloss": 0.009, "mean_accuracy": 0.925, "std_accuracy": 0.007, "mean_train_logloss": 0.134}, "pairwise_logloss_tests": {"alpha": 0.05, "raw": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "alternative": "two-sided", "t_statistic": -4.156, "p_value": 0.014, "mean_difference": -0.023, "direction_interpretation": "negative_favors_first_model_for_logloss"}, "... (2 van 3 items weggelaten)"], "holm_corrected": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "alternative": "two-sided", "t_statistic": -4.156, "p_value": 0.014, "mean_difference": -0.023, "direction_interpretation": "negative_favors_first_model_for_logloss", "holm_adjusted_p_value": 0.034, "holm_threshold_for_rank": 0.025, "reject_null_at_family_alpha_0_05": true}, "... (2 van 3 items weggelaten)"]}}, "scenario_30": {"status": "completed", "seeds": [2000, "... (29 van 30 items weggelaten; mean=2014.5, min=2000, max=2029)"], "node_tuning": {"tuning_seeds": [2000, "... (4 van 5 items weggelaten; mean=2002.0, min=2000, max=2004)"], "best_config": {"lr": 0.01, "patience": 15, "weight_decay": 0.0, "batch_size": 64, "max_epochs": 120, "num_trees": 32, "num_layers": 1, "depth": 4, "tree_dim": 5, "input_dropout": 0.0}, "best_mean_validation_logloss": 0.24, "all_configs": [{"lr": 0.001, "patience": 10, "weight_decay": 0.0, "batch_size": 64, "max_epochs": 120, "num_trees": 32, "num_layers": 1, "depth": 4, "tree_dim": 5, "input_dropout": 0.0, "tuning_seeds": [2000, "... (4 van 5 items weggelaten; mean=2002.0, min=2000, max=2004)"], "mean_best_val_logloss": 0.331, "std_best_val_logloss": 0.003, "mean_best_epoch": 120.0, "runtime_seconds": 24.546}, "... (8 van 9 items weggelaten)"]}, "mlp_runs": [{"test_logloss": 0.251, "train_logloss": 0.114, "test_accuracy": 0.91, "train_accuracy": 0.971, "best_epoch": 73, "epochs_ran": 88, "first_val_logloss": 0.666, "best_val_logloss": 0.235, "val_improvement": 0.431, "runtime_seconds": 1.14}, "... (29 van 30 items weggelaten)"], "catboost_runs": [{"test_logloss": 0.226, "train_logloss": 0.027, "test_accuracy": 0.907, "train_accuracy": 1.0, "best_epoch": 365, "epochs_ran": 365, "first_val_logloss": 0.671, "best_val_logloss": 0.259, "val_improvement": 0.412, "runtime_seconds": 2.013}, "... (29 van 30 items weggelaten)"], "node_runs": [{"test_logloss": 0.228, "train_logloss": 0.112, "test_accuracy": 0.927, "train_accuracy": 0.987, "best_epoch": 104, "epochs_ran": 119, "first_val_logloss": 0.661, "best_val_logloss": 0.242, "val_improvement": 0.418, "runtime_seconds": 5.269}, "... (29 van 30 items weggelaten)"], "mlp_summary": {"mean_logloss": 0.252, "std_logloss": 0.016, "mean_accuracy": 0.902, "std_accuracy": 0.009, "mean_train_logloss": 0.146}, "catboost_summary": {"mean_logloss": 0.234, "std_logloss": 0.007, "mean_accuracy": 0.912, "std_accuracy": 0.005, "mean_train_logloss": 0.04}, "node_summary": {"mean_logloss": 0.23, "std_logloss": 0.007, "mean_accuracy": 0.92, "std_accuracy": 0.007, "mean_train_logloss": 0.133}, "pairwise_logloss_tests": {"alpha": 0.05, "raw": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "alternative": "two-sided", "t_statistic": -5.449, "p_value": 0.0, "mean_difference": -0.018, "direction_interpretation": "negative_favors_first_model_for_logloss"}, "... (2 van 3 items weggelaten)"], "holm_corrected": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "alternative": "two-sided", "t_statistic": -5.449, "p_value": 0.0, "mean_difference": -0.018, "direction_interpretation": "negative_favors_first_model_for_logloss", "holm_adjusted_p_value": 0.0, "holm_threshold_for_rank": 0.025, "reject_null_at_family_alpha_0_05": true}, "... (2 van 3 items weggelaten)"]}}, "pooled_across_scenarios": {"n_total_runs_per_model": 35, "summaries": {"MLP": {"mean_logloss": 0.252, "std_logloss": 0.015, "mean_accuracy": 0.902, "std_accuracy": 0.009, "mean_train_logloss": 0.148}, "CatBoost": {"mean_logloss": 0.234, "std_logloss": 0.007, "mean_accuracy": 0.912, "std_accuracy": 0.004, "mean_train_logloss": 0.04}, "NODE": {"mean_logloss": 0.229, "std_logloss": 0.007, "mean_accuracy": 0.921, "std_accuracy": 0.007, "mean_train_logloss": 0.133}}, "pairwise_logloss_tests": {"alpha": 0.05, "raw": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "alternative": "two-sided", "t_statistic": -6.4, "p_value": 0.0, "mean_difference": -0.019, "direction_interpretation": "negative_favors_first_model_for_logloss"}, "... (2 van 3 items weggelaten)"], "holm_corrected": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "alternative": "two-sided", "t_statistic": -6.4, "p_value": 0.0, "mean_difference": -0.019, "direction_interpretation": "negative_favors_first_model_for_logloss", "holm_adjusted_p_value": 0.0, "holm_threshold_for_rank": 0.025, "reject_null_at_family_alpha_0_05": true}, "... (2 van 3 items weggelaten)"]}}, "hypothesis_test": {"alpha": 0.05, "criterion": "NODE should outperform both baselines in mean accuracy with Holm-corrected paired one-sided t-tests; logloss comparisons reported per protocol.", "node_better_than_mlp_and_catboost_in_mean_logloss": true, "node_significantly_better_than_mlp_and_catboost_on_logloss": true, "node_better_than_mlp_and_catboost_in_mean_accuracy": true, "node_significantly_better_than_mlp_and_catboost_on_accuracy": true, "accuracy_pairwise_tests_holm": [{"comparison": "NODE_minus_MLP", "metric": "test_accuracy", "alternative": "NODE_greater", "t_statistic": 10.765, "p_value_one_sided": 0.0, "mean_difference": 0.019, "holm_adjusted_p_value": 0.0, "holm_threshold_for_rank": 0.025, "reject_null_at_family_alpha_0_05": true}, {"comparison": "NODE_minus_CatBoost", "metric": "test_accuracy", "alternative": "NODE_greater", "t_statistic": 6.28, "p_value_one_sided": 0.0, "mean_difference": 0.01, "holm_adjusted_p_value": 0.0, "holm_threshold_for_rank": 0.05, "reject_null_at_family_alpha_0_05": true}], "supported_at_alpha_0_05": true}}, "training_convergence": {"MLP": {"5": {"max_epochs": 120, "patience": 15, "best_epochs": [71, "... (4 van 5 items weggelaten; mean=47.6, min=36, max=71)"]}, "30": {"max_epochs": 120, "patience": 15, "best_epochs": [73, "... (29 van 30 items weggelaten; mean=50.2, min=31, max=81)"]}}, "CatBoost": {"5": {"max_epochs": 500, "patience": 40, "best_epochs": [301, "... (4 van 5 items weggelaten; mean=300.6, min=258, max=347)"]}, "30": {"max_epochs": 500, "patience": 40, "best_epochs": [365, "... (29 van 30 items weggelaten; mean=294.8, min=192, max=369)"]}}, "NODE": {"5": {"max_epochs": 120, "patience": 20, "best_epochs": [71, "... (4 van 5 items weggelaten; mean=68.8, min=51, max=95)"]}, "30": {"max_epochs": 120, "patience": 15, "best_epochs": [104, "... (29 van 30 items weggelaten; mean=69.167, min=45, max=104)"]}}}, "sanity_checks": [{"name": "MLP_better_than_chance_logloss_n5", "passes": true, "mean_logloss": 0.253, "chance_logloss": 0.693}, "... (30 van 31 items weggelaten)"], "warnings": ["Synthetic data give controlled conditions but external validity to real tabular datasets remains limited."], "runtime_seconds": 612.057}
```

## Stdout (laatste 3000 tekens)

```
y stop at epoch 78
      NODE done: test_logloss=0.22986, test_acc=0.9233, best_epoch=63
    Seed 2027 (28/30)
      MLP seed=2027 epoch=1 val_logloss=0.67169 best=0.67169 bad=0
      MLP seed=2027 epoch=20 val_logloss=0.29210 best=0.29210 bad=0
      MLP seed=2027 epoch=40 val_logloss=0.26401 best=0.26351 bad=1
      MLP seed=2027 epoch=60 val_logloss=0.24533 best=0.24279 bad=6
      MLP seed=2027 early stop at epoch 76
      MLP done: test_logloss=0.25784, test_acc=0.8933, best_epoch=61
      CatBoost done: test_logloss=0.24409, test_acc=0.9133, best_iter=265
      NODE seed=2027 epoch=1 val_logloss=0.66347 best=0.66347 bad=0
      NODE seed=2027 epoch=20 val_logloss=0.29740 best=0.29588 bad=1
      NODE seed=2027 epoch=40 val_logloss=0.25828 best=0.25828 bad=0
      NODE seed=2027 epoch=60 val_logloss=0.24185 best=0.24185 bad=0
      NODE seed=2027 epoch=80 val_logloss=0.23665 best=0.23384 bad=3
      NODE seed=2027 epoch=100 val_logloss=0.24444 best=0.23357 bad=12
      NODE seed=2027 early stop at epoch 103
      NODE done: test_logloss=0.22124, test_acc=0.9200, best_epoch=88
    Seed 2028 (29/30)
      MLP seed=2028 epoch=1 val_logloss=0.66779 best=0.66779 bad=0
      MLP seed=2028 epoch=20 val_logloss=0.29792 best=0.29792 bad=0
      MLP seed=2028 epoch=40 val_logloss=0.28310 best=0.28055 bad=3
      MLP seed=2028 early stop at epoch 57
      MLP done: test_logloss=0.24093, test_acc=0.9133, best_epoch=42
      CatBoost done: test_logloss=0.22984, test_acc=0.9100, best_iter=277
      NODE seed=2028 epoch=1 val_logloss=0.66278 best=0.66278 bad=0
      NODE seed=2028 epoch=20 val_logloss=0.28447 best=0.28447 bad=0
      NODE seed=2028 epoch=40 val_logloss=0.24071 best=0.24071 bad=0
      NODE seed=2028 epoch=60 val_logloss=0.23712 best=0.23434 bad=8
      NODE seed=2028 early stop at epoch 67
      NODE done: test_logloss=0.23393, test_acc=0.9200, best_epoch=52
    Seed 2029 (30/30)
      MLP seed=2029 epoch=1 val_logloss=0.66010 best=0.66010 bad=0
      MLP seed=2029 epoch=20 val_logloss=0.30195 best=0.30195 bad=0
      MLP seed=2029 epoch=40 val_logloss=0.24481 best=0.24460 bad=1
      MLP seed=2029 epoch=60 val_logloss=0.24076 best=0.23323 bad=12
      MLP seed=2029 early stop at epoch 63
      MLP done: test_logloss=0.24182, test_acc=0.9000, best_epoch=48
      CatBoost done: test_logloss=0.24025, test_acc=0.9067, best_iter=234
      NODE seed=2029 epoch=1 val_logloss=0.65915 best=0.65915 bad=0
      NODE seed=2029 epoch=20 val_logloss=0.28632 best=0.28632 bad=0
      NODE seed=2029 epoch=40 val_logloss=0.25571 best=0.25532 bad=3
      NODE seed=2029 epoch=60 val_logloss=0.23317 best=0.23317 bad=0
      NODE seed=2029 early stop at epoch 75
      NODE done: test_logloss=0.23524, test_acc=0.9167, best_epoch=60
[5/9] Pooled summaries and pairwise logloss tests...
[6/9] Accuracy significance check for hypothesis (NODE > both)...
[7/9] Sanity checks + convergence checks...
[8/9] Plotting to /app/plot.png...
[9/9] Done.
Wrote /app/output.json

```

## Code

```python
import json, os, time, traceback, warnings
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import log_loss, accuracy_score
from scipy.stats import ttest_rel, t as student_t

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

from catboost import CatBoostClassifier
import requests  # dependency for pytorch_tabular
from pytorch_tabular.models.node.architecture_blocks import DenseODSTBlock
from pytorch_tabular.models.common.layers.activations import entmax15, entmoid15

warnings.filterwarnings('ignore', message='Data-aware initialization is performed on less than 1000 data points.*')


def write_json(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=2)
    os.replace(tmp, path)


def holm_correction(pvals, alpha=0.05):
    pvals = np.asarray(pvals, float)
    m = len(pvals)
    order = np.argsort(pvals)
    adjusted = np.empty(m, float)
    thresholds = np.empty(m, float)
    running = 0.0
    for rank, idx in enumerate(order):
        adj = (m - rank) * pvals[idx]
        running = max(running, adj)
        adjusted[idx] = min(1.0, running)
        thresholds[idx] = alpha / (m - rank)
    reject = [bool(adjusted[i] <= alpha) for i in range(m)]
    return adjusted.tolist(), thresholds.tolist(), reject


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


class NODEClassifier(nn.Module):
    """NODE per paper via official DenseODSTBlock from pytorch_tabular.models.node."""

    def __init__(self, in_dim, num_trees=32, num_layers=1, depth=4, tree_dim=5, input_dropout=0.0):
        super().__init__()
        self.block = DenseODSTBlock(
            input_dim=in_dim,
            num_trees=num_trees,
            num_layers=num_layers,
            tree_output_dim=tree_dim,
            flatten_output=False,
            depth=depth,
            choice_function=entmax15,
            bin_function=entmoid15,
            input_dropout=input_dropout,
        )

    def forward(self, x):
        out = self.block(x)  # [B, trees_total, tree_dim]
        logits = out[..., :2].mean(dim=-2)  # official NODE-style subset/aggregation for binary logits
        return logits


def train_torch_model(
    model,
    seed,
    train_ds,
    X_train_t,
    y_train,
    X_val_t,
    y_val,
    X_test_t,
    y_test,
    lr,
    weight_decay,
    batch_size,
    max_epochs,
    patience,
    model_name,
):
    torch.manual_seed(seed)
    np.random.seed(seed)
    g = torch.Generator()
    g.manual_seed(seed)

    loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True, generator=g)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    criterion = nn.CrossEntropyLoss()

    best_val = float('inf')
    best_state = None
    best_epoch = 0
    bad_epochs = 0
    first_val = None
    last_epoch = 0

    t0 = time.time()
    for epoch in range(1, max_epochs + 1):
        last_epoch = epoch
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
            first_val = float(val_ll)

        if val_ll < best_val - 1e-7:
            best_val = float(val_ll)
            best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
            best_epoch = epoch
            bad_epochs = 0
        else:
            bad_epochs += 1

        if epoch == 1 or epoch % 20 == 0:
            print(
                f"      {model_name} seed={seed} epoch={epoch} val_logloss={val_ll:.5f} "
                f"best={best_val:.5f} bad={bad_epochs}"
            )

        if bad_epochs >= patience:
            print(f"      {model_name} seed={seed} early stop at epoch {epoch}")
            break

    if best_state is not None:
        model.load_state_dict(best_state)

    model.eval()
    with torch.no_grad():
        train_probs = torch.softmax(model(X_train_t), dim=1).cpu().numpy()
        test_probs = torch.softmax(model(X_test_t), dim=1).cpu().numpy()

    train_pred = np.argmax(train_probs, axis=1)
    test_pred = np.argmax(test_probs, axis=1)

    train_ll = log_loss(y_train, train_probs, labels=[0, 1])
    test_ll = log_loss(y_test, test_probs, labels=[0, 1])

    return {
        'test_logloss': float(test_ll),
        'train_logloss': float(train_ll),
        'test_accuracy': float(accuracy_score(y_test, test_pred)),
        'train_accuracy': float(accuracy_score(y_train, train_pred)),
        'best_epoch': int(best_epoch),
        'epochs_ran': int(last_epoch),
        'first_val_logloss': float(first_val) if first_val is not None else None,
        'best_val_logloss': float(best_val),
        'val_improvement': float(first_val - best_val) if first_val is not None else None,
        'runtime_seconds': float(time.time() - t0),
    }


def train_catboost(seed, X_train, y_train, X_val, y_val, X_test, y_test):
    t0 = time.time()
    model = CatBoostClassifier(
        loss_function='Logloss',
        eval_metric='Logloss',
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

    train_probs_1 = model.predict_proba(X_train)[:, 1]
    test_probs_1 = model.predict_proba(X_test)[:, 1]

    train_ll = log_loss(y_train, train_probs_1, labels=[0, 1])
    test_ll = log_loss(y_test, test_probs_1, labels=[0, 1])

    train_pred = (train_probs_1 >= 0.5).astype(np.int64)
    test_pred = (test_probs_1 >= 0.5).astype(np.int64)

    evals = model.get_evals_result()
    first_val = None
    best_val = None
    if isinstance(evals, dict) and 'validation' in evals and 'Logloss' in evals['validation']:
        hist = evals['validation']['Logloss']
        if len(hist) > 0:
            first_val = float(hist[0])
            best_val = float(np.min(hist))

    best_iter = int(model.get_best_iteration() + 1)

    return {
        'test_logloss': float(test_ll),
        'train_logloss': float(train_ll),
        'test_accuracy': float(accuracy_score(y_test, test_pred)),
        'train_accuracy': float(accuracy_score(y_train, train_pred)),
        'best_epoch': int(best_iter),
        'epochs_ran': int(model.tree_count_),
        'first_val_logloss': first_val,
        'best_val_logloss': best_val,
        'val_improvement': (first_val - best_val) if (first_val is not None and best_val is not None) else None,
        'runtime_seconds': float(time.time() - t0),
    }


def summarize_runs(runs):
    test_ll = np.array([r['test_logloss'] for r in runs], dtype=float)
    test_acc = np.array([r['test_accuracy'] for r in runs], dtype=float)
    train_ll = np.array([r['train_logloss'] for r in runs], dtype=float)
    return {
        'mean_logloss': float(np.mean(test_ll)),
        'std_logloss': float(np.std(test_ll, ddof=1)) if len(test_ll) > 1 else 0.0,
        'mean_accuracy': float(np.mean(test_acc)),
        'std_accuracy': float(np.std(test_acc, ddof=1)) if len(test_acc) > 1 else 0.0,
        'mean_train_logloss': float(np.mean(train_ll)),
    }


def pairwise_tests_logloss(model_runs_dict, alpha=0.05):
    pairs = [
        ('CatBoost', 'MLP'),
        ('NODE', 'MLP'),
        ('NODE', 'CatBoost'),
    ]

    raw = []
    pvals = []
    for a, b in pairs:
        arr_a = np.array([r['test_logloss'] for r in model_runs_dict[a]], dtype=float)
        arr_b = np.array([r['test_logloss'] for r in model_runs_dict[b]], dtype=float)
        t_stat, p_val = ttest_rel(arr_a, arr_b)
        diff = arr_a - arr_b
        raw.append(
            {
                'comparison': f'{a}_minus_{b}',
                'metric': 'test_logloss',
                'alternative': 'two-sided',
                't_statistic': float(t_stat),
                'p_value': float(p_val),
                'mean_difference': float(np.mean(diff)),
                'direction_interpretation': 'negative_favors_first_model_for_logloss'
                if np.mean(diff) < 0
                else 'positive_favors_second_model_for_logloss',
            }
        )
        pvals.append(float(p_val))

    adjusted, thresholds, reject = holm_correction(pvals, alpha=alpha)
    corrected = []
    for i, row in enumerate(raw):
        corrected.append(
            {
                **row,
                'holm_adjusted_p_value': float(adjusted[i]),
                'holm_threshold_for_rank': float(thresholds[i]),
                'reject_null_at_family_alpha_0_05': bool(reject[i]),
            }
        )

    return {
        'alpha': alpha,
        'raw': raw,
        'holm_corrected': corrected,
    }


def one_sided_paired_ttest_greater(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    diff = a - b
    if np.allclose(diff, 0.0):
        return 0.0, 1.0, 0.0
    t_stat, _ = ttest_rel(a, b)
    df = len(a) - 1
    p_one = 1.0 - student_t.cdf(t_stat, df)
    return float(t_stat), float(p_one), float(np.mean(diff))


def convergence_tail_check(best_epochs, max_epochs, patience):
    tail = max(patience, int(np.ceil(0.1 * max_epochs)), 2)
    start = max_epochs - tail + 1
    frac = float(np.mean([ep >= start for ep in best_epochs])) if len(best_epochs) else 1.0
    return {
        'tail_window_size': int(tail),
        'tail_epoch_start': int(start),
        'fraction_best_in_tail': frac,
        'passes_rule': bool(frac <= 0.30),
    }


def tune_node_config(
    tune_seeds,
    train_ds,
    X_train_t,
    y_train,
    X_val_t,
    y_val,
    X_test_t,
    y_test,
    in_features,
):
    search_grid = []
    for lr in [1e-3, 3e-3, 1e-2]:
        for patience in [10, 15, 20]:
            search_grid.append(
                {
                    'lr': lr,
                    'patience': patience,
                    'weight_decay': 1e-4,
                    'batch_size': 64,
                    'max_epochs': 120,
                    'num_trees': 32,
                    'num_layers': 1,
                    'depth': 4,
                    'tree_dim': 5,
                    'input_dropout': 0.0,
                }
            )

    best_cfg = None
    best_val = float('inf')
    tuning_table = []

    print(f"    NODE tuning: {len(search_grid)} configs x {len(tune_seeds)} seeds")
    for i, cfg in enumerate(search_grid, start=1):
        t_cfg = time.time()
        val_scores = []
        best_epochs = []
        for seed in tune_seeds:
            model = NODEClassifier(
                in_dim=in_features,
                num_trees=cfg['num_trees'],
                num_layers=cfg['num_layers'],
                depth=cfg['depth'],
                tree_dim=cfg['tree_dim'],
                input_dropout=cfg['input_dropout'],
            )
            res = train_torch_model(
                model=model,
                seed=seed,
                train_ds=train_ds,
                X_train_t=X_train_t,
                y_train=y_train,
                X_val_t=X_val_t,
                y_val=y_val,
                X_test_t=X_test_t,
                y_test=y_test,
                lr=cfg['lr'],
                weight_decay=cfg['weight_decay'],
                batch_size=cfg['batch_size'],
                max_epochs=cfg['max_epochs'],
                patience=cfg['patience'],
                model_name='NODE[tune]',
            )
            val_scores.append(res['best_val_logloss'])
            best_epochs.append(res['best_epoch'])

        cfg_mean = float(np.mean(val_scores))
        row = {
            **cfg,
            'tuning_seeds': tune_seeds,
            'mean_best_val_logloss': cfg_mean,
            'std_best_val_logloss': float(np.std(val_scores, ddof=1)) if len(val_scores) > 1 else 0.0,
            'mean_best_epoch': float(np.mean(best_epochs)),
            'runtime_seconds': float(time.time() - t_cfg),
        }
        tuning_table.append(row)

        if cfg_mean < best_val:
            best_val = cfg_mean
            best_cfg = cfg

        if i == 1 or i % 3 == 0 or i == len(search_grid):
            print(
                f"      tuning cfg {i}/{len(search_grid)}: mean_best_val={cfg_mean:.5f}; "
                f"current_best={best_val:.5f}"
            )

    return best_cfg, best_val, tuning_table


def main():
    torch.set_num_threads(2)

    output = {
        'dataset_used': 'synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03)',
        'deviations': [],
        'experiment': {
            'topic': 'Gradient-boosted trees versus neural networks on small tabular datasets',
            'global_seed': 123,
            'seed_scenarios': {
                '5': list(range(1000, 1005)),
                '30': list(range(2000, 2030)),
            },
            'mlp_config': {
                'architecture': [32, 16],
                'activation': 'ReLU',
                'optimizer': 'Adam',
                'learning_rate': 0.001,
                'weight_decay': 0.0001,
                'batch_size': 64,
                'max_epochs': 120,
                'early_stopping_patience': 15,
            },
            'catboost_config': {
                'iterations': 500,
                'learning_rate': 0.05,
                'depth': 6,
                'l2_leaf_reg': 3.0,
                'early_stopping_rounds': 40,
            },
            'node_implementation': {
                'source': 'pytorch_tabular.models.node.architecture_blocks.DenseODSTBlock + entmax15/entmoid15',
                'node_architecture': {
                    'num_trees': 32,
                    'num_layers': 1,
                    'depth': 4,
                    'tree_dim': 5,
                    'input_dropout': 0.0,
                },
                'head': 'NODE subset head: take first 2 channels and mean across tree dimension',
            },
            'node_tuning_search_space': {
                'learning_rates': [1e-3, 3e-3, 1e-2],
                'patience_values': [10, 15, 20],
                'fixed_weight_decay': 1e-4,
                'fixed_batch_size': 64,
                'fixed_max_epochs': 120,
            },
            'multiple_comparison_correction': 'Holm',
            'primary_metric': 'test_logloss',
        },
        'results': {},
        'training_convergence': {
            'MLP': {},
            'CatBoost': {},
            'NODE': {},
        },
        'sanity_checks': [],
        'warnings': [],
    }

    write_json('/app/output.json', output)

    try:
        t_all = time.time()

        print('[1/9] Generating and inspecting synthetic dataset...')
        X, y = make_classification(
            n_samples=1500,
            n_features=20,
            n_informative=10,
            n_redundant=5,
            n_repeated=0,
            n_classes=2,
            n_clusters_per_class=2,
            class_sep=1.0,
            flip_y=0.03,
            weights=[0.5, 0.5],
            random_state=123,
        )
        y = y.astype(np.int64)
        print(f"  Data shape: {X.shape}, class counts: {np.bincount(y).tolist()}")

        print('[2/9] Stratified split train/val/test = 60/20/20...')
        X_train, X_tmp, y_train, y_tmp = train_test_split(
            X, y, test_size=0.4, stratify=y, random_state=123
        )
        X_val, X_test, y_val, y_test = train_test_split(
            X_tmp, y_tmp, test_size=0.5, stratify=y_tmp, random_state=123
        )
        print(f"  Sizes train/val/test: {len(y_train)}/{len(y_val)}/{len(y_test)}")
        print(
            '  Class counts:',
            {
                'train': np.bincount(y_train).tolist(),
                'val': np.bincount(y_val).tolist(),
                'test': np.bincount(y_test).tolist(),
            },
        )

        print('[3/9] Standardization for neural models...')
        scaler = StandardScaler().fit(X_train)
        X_train_s = scaler.transform(X_train).astype(np.float32)
        X_val_s = scaler.transform(X_val).astype(np.float32)
        X_test_s = scaler.transform(X_test).astype(np.float32)

        train_ds = TensorDataset(
            torch.from_numpy(X_train_s),
            torch.from_numpy(y_train.astype(np.int64)),
        )
        X_train_t = torch.from_numpy(X_train_s)
        X_val_t = torch.from_numpy(X_val_s)
        X_test_t = torch.from_numpy(X_test_s)

        chance_prob = np.repeat(np.mean(y_train), len(y_test))
        chance_logloss = float(log_loss(y_test, chance_prob, labels=[0, 1]))
        chance_acc = float(max(np.mean(y_test == 0), np.mean(y_test == 1)))

        scenarios = {
            5: list(range(1000, 1005)),
            30: list(range(2000, 2030)),
        }

        output['results']['seed_overlap_check'] = {
            'scenario_5_n': len(set(scenarios[5])),
            'scenario_30_n': len(set(scenarios[30])),
            'overlap_count': int(len(set(scenarios[5]).intersection(set(scenarios[30])))),
        }
        write_json('/app/output.json', output)

        all_results = {}
        pooled_runs = {'MLP': [], 'CatBoost': [], 'NODE': []}

        print('[4/9] Running scenario loop with NODE tuning + model training...')
        for n_seeds, seeds in scenarios.items():
            print(f"  Scenario {n_seeds}: {len(seeds)} seeds")

            tune_seeds = seeds[:5]
            best_node_cfg, best_node_val, tuning_table = tune_node_config(
                tune_seeds=tune_seeds,
                train_ds=train_ds,
                X_train_t=X_train_t,
                y_train=y_train,
                X_val_t=X_val_t,
                y_val=y_val,
                X_test_t=X_test_t,
                y_test=y_test,
                in_features=X_train_s.shape[1],
            )
            print(f"    Selected NODE config for scenario {n_seeds}: {best_node_cfg}, mean_best_val={best_node_val:.5f}")

            mlp_runs = []
            cat_runs = []
            node_runs = []

            for i, seed in enumerate(seeds, start=1):
                print(f"    Seed {seed} ({i}/{len(seeds)})")

                mlp_model = SmallMLP(in_dim=X_train_s.shape[1])
                mlp_res = train_torch_model(
                    model=mlp_model,
                    seed=seed,
                    train_ds=train_ds,
                    X_train_t=X_train_t,
                    y_train=y_train,
                    X_val_t=X_val_t,
                    y_val=y_val,
                    X_test_t=X_test_t,
                    y_test=y_test,
                    lr=1e-3,
                    weight_decay=1e-4,
                    batch_size=64,
                    max_epochs=120,
                    patience=15,
                    model_name='MLP',
                )
                mlp_runs.append(mlp_res)
                print(
                    f"      MLP done: test_logloss={mlp_res['test_logloss']:.5f}, "
                    f"test_acc={mlp_res['test_accuracy']:.4f}, best_epoch={mlp_res['best_epoch']}"
                )

                cat_res = train_catboost(
                    seed=seed,
                    X_train=X_train,
                    y_train=y_train,
                    X_val=X_val,
                    y_val=y_val,
                    X_test=X_test,
                    y_test=y_test,
                )
                cat_runs.append(cat_res)
                print(
                    f"      CatBoost done: test_logloss={cat_res['test_logloss']:.5f}, "
                    f"test_acc={cat_res['test_accuracy']:.4f}, best_iter={cat_res['best_epoch']}"
                )

                node_model = NODEClassifier(
                    in_dim=X_train_s.shape[1],
                    num_trees=best_node_cfg['num_trees'],
                    num_layers=best_node_cfg['num_layers'],
                    depth=best_node_cfg['depth'],
                    tree_dim=best_node_cfg['tree_dim'],
                    input_dropout=best_node_cfg['input_dropout'],
                )
                node_res = train_torch_model(
                    model=node_model,
                    seed=seed,
                    train_ds=train_ds,
                    X_train_t=X_train_t,
                    y_train=y_train,
                    X_val_t=X_val_t,
                    y_val=y_val,
                    X_test_t=X_test_t,
                    y_test=y_test,
                    lr=best_node_cfg['lr'],
                    weight_decay=best_node_cfg['weight_decay'],
                    batch_size=best_node_cfg['batch_size'],
                    max_epochs=best_node_cfg['max_epochs'],
                    patience=best_node_cfg['patience'],
                    model_name='NODE',
                )
                node_runs.append(node_res)
                print(
                    f"      NODE done: test_logloss={node_res['test_logloss']:.5f}, "
                    f"test_acc={node_res['test_accuracy']:.4f}, best_epoch={node_res['best_epoch']}"
                )

                output['results'][f'scenario_{n_seeds}'] = {
                    'status': 'running',
                    'progress': {'completed': i, 'total': len(seeds)},
                    'latest_seed': seed,
                    'node_tuning_best_config': best_node_cfg,
                }
                write_json('/app/output.json', output)

            pooled_runs['MLP'].extend(mlp_runs)
            pooled_runs['CatBoost'].extend(cat_runs)
            pooled_runs['NODE'].extend(node_runs)

            model_runs = {'MLP': mlp_runs, 'CatBoost': cat_runs, 'NODE': node_runs}
            scenario_result = {
                'seeds': seeds,
                'node_tuning': {
                    'tuning_seeds': tune_seeds,
                    'best_config': best_node_cfg,
                    'best_mean_validation_logloss': float(best_node_val),
                    'all_configs': tuning_table,
                },
                'mlp_runs': mlp_runs,
                'catboost_runs': cat_runs,
                'node_runs': node_runs,
                'mlp_summary': summarize_runs(mlp_runs),
                'catboost_summary': summarize_runs(cat_runs),
                'node_summary': summarize_runs(node_runs),
                'pairwise_logloss_tests': pairwise_tests_logloss(model_runs, alpha=0.05),
            }
            all_results[n_seeds] = scenario_result

            output['training_convergence']['MLP'][str(n_seeds)] = {
                'max_epochs': 120,
                'patience': 15,
                'best_epochs': [int(r['best_epoch']) for r in mlp_runs],
            }
            output['training_convergence']['CatBoost'][str(n_seeds)] = {
                'max_epochs': 500,
                'patience': 40,
                'best_epochs': [int(r['best_epoch']) for r in cat_runs],
            }
            output['training_convergence']['NODE'][str(n_seeds)] = {
                'max_epochs': int(best_node_cfg['max_epochs']),
                'patience': int(best_node_cfg['patience']),
                'best_epochs': [int(r['best_epoch']) for r in node_runs],
            }

            output['results'][f'scenario_{n_seeds}'] = {'status': 'completed', **scenario_result}
            write_json('/app/output.json', output)

        print('[5/9] Pooled summaries and pairwise logloss tests...')
        pooled_summary = {
            'MLP': summarize_runs(pooled_runs['MLP']),
            'CatBoost': summarize_runs(pooled_runs['CatBoost']),
            'NODE': summarize_runs(pooled_runs['NODE']),
        }
        pooled_tests = pairwise_tests_logloss(pooled_runs, alpha=0.05)

        output['results']['pooled_across_scenarios'] = {
            'n_total_runs_per_model': len(pooled_runs['MLP']),
            'summaries': pooled_summary,
            'pairwise_logloss_tests': pooled_tests,
        }

        print('[6/9] Accuracy significance check for hypothesis (NODE > both)...')
        node_acc = np.array([r['test_accuracy'] for r in pooled_runs['NODE']], dtype=float)
        mlp_acc = np.array([r['test_accuracy'] for r in pooled_runs['MLP']], dtype=float)
        cat_acc = np.array([r['test_accuracy'] for r in pooled_runs['CatBoost']], dtype=float)

        t_nm, p_nm, d_nm = one_sided_paired_ttest_greater(node_acc, mlp_acc)
        t_nc, p_nc, d_nc = one_sided_paired_ttest_greater(node_acc, cat_acc)

        pvals_acc = [p_nm, p_nc]
        adj_acc, thr_acc, rej_acc = holm_correction(pvals_acc, alpha=0.05)
        acc_tests = [
            {
                'comparison': 'NODE_minus_MLP',
                'metric': 'test_accuracy',
                'alternative': 'NODE_greater',
                't_statistic': float(t_nm),
                'p_value_one_sided': float(p_nm),
                'mean_difference': float(d_nm),
                'holm_adjusted_p_value': float(adj_acc[0]),
                'holm_threshold_for_rank': float(thr_acc[0]),
                'reject_null_at_family_alpha_0_05': bool(rej_acc[0]),
            },
            {
                'comparison': 'NODE_minus_CatBoost',
                'metric': 'test_accuracy',
                'alternative': 'NODE_greater',
                't_statistic': float(t_nc),
                'p_value_one_sided': float(p_nc),
                'mean_difference': float(d_nc),
                'holm_adjusted_p_value': float(adj_acc[1]),
                'holm_threshold_for_rank': float(thr_acc[1]),
                'reject_null_at_family_alpha_0_05': bool(rej_acc[1]),
            },
        ]

        node_mean_ll = pooled_summary['NODE']['mean_logloss']
        node_mean_acc = pooled_summary['NODE']['mean_accuracy']
        mlp_mean_ll = pooled_summary['MLP']['mean_logloss']
        cat_mean_ll = pooled_summary['CatBoost']['mean_logloss']
        mlp_mean_acc = pooled_summary['MLP']['mean_accuracy']
        cat_mean_acc = pooled_summary['CatBoost']['mean_accuracy']

        holm_rows = pooled_tests['holm_corrected']
        node_vs_mlp_ll = next(r for r in holm_rows if r['comparison'] == 'NODE_minus_MLP')
        node_vs_cat_ll = next(r for r in holm_rows if r['comparison'] == 'NODE_minus_CatBoost')

        node_better_mean_logloss = bool((node_mean_ll < mlp_mean_ll) and (node_mean_ll < cat_mean_ll))
        node_sig_better_logloss = bool(
            node_vs_mlp_ll['reject_null_at_family_alpha_0_05']
            and node_vs_cat_ll['reject_null_at_family_alpha_0_05']
            and node_vs_mlp_ll['mean_difference'] < 0
            and node_vs_cat_ll['mean_difference'] < 0
        )
        node_better_mean_accuracy = bool((node_mean_acc > mlp_mean_acc) and (node_mean_acc > cat_mean_acc))
        node_sig_better_accuracy = bool(rej_acc[0] and rej_acc[1] and d_nm > 0 and d_nc > 0)

        output['results']['hypothesis_test'] = {
            'alpha': 0.05,
            'criterion': 'NODE should outperform both baselines in mean accuracy with Holm-corrected paired one-sided t-tests; logloss comparisons reported per protocol.',
            'node_better_than_mlp_and_catboost_in_mean_logloss': node_better_mean_logloss,
            'node_significantly_better_than_mlp_and_catboost_on_logloss': node_sig_better_logloss,
            'node_better_than_mlp_and_catboost_in_mean_accuracy': node_better_mean_accuracy,
            'node_significantly_better_than_mlp_and_catboost_on_accuracy': node_sig_better_accuracy,
            'accuracy_pairwise_tests_holm': acc_tests,
            'supported_at_alpha_0_05': bool(node_better_mean_accuracy and node_sig_better_accuracy),
        }

        print('[7/9] Sanity checks + convergence checks...')
        sanity = []
        for scen in [5, 30]:
            scen_key = f'scenario_{scen}'
            scen_res = output['results'][scen_key]

            for model_key, summary_key in [
                ('MLP', 'mlp_summary'),
                ('CatBoost', 'catboost_summary'),
                ('NODE', 'node_summary'),
            ]:
                m = scen_res[summary_key]
                sanity.append(
                    {
                        'name': f'{model_key}_better_than_chance_logloss_n{scen}',
                        'passes': bool(m['mean_logloss'] < chance_logloss),
                        'mean_logloss': float(m['mean_logloss']),
                        'chance_logloss': float(chance_logloss),
                    }
                )
                sanity.append(
                    {
                        'name': f'{model_key}_better_than_chance_accuracy_n{scen}',
                        'passes': bool(m['mean_accuracy'] > chance_acc),
                        'mean_accuracy': float(m['mean_accuracy']),
                        'chance_accuracy': float(chance_acc),
                    }
                )

            for model_name, run_key in [
                ('MLP', 'mlp_runs'),
                ('CatBoost', 'catboost_runs'),
                ('NODE', 'node_runs'),
            ]:
                improvements = [r['val_improvement'] for r in scen_res[run_key] if r['val_improvement'] is not None]
                sanity.append(
                    {
                        'name': f'{model_name}_validation_logloss_decreased_n{scen}',
                        'passes': bool(np.median(improvements) > 0),
                        'median_val_improvement': float(np.median(improvements)) if len(improvements) else None,
                    }
                )

                train_ll = np.array([r['train_logloss'] for r in scen_res[run_key]], dtype=float)
                test_ll = np.array([r['test_logloss'] for r in scen_res[run_key]], dtype=float)
                sanity.append(
                    {
                        'name': f'{model_name}_train_logloss_not_worse_than_test_n{scen}',
                        'passes': bool(np.mean(train_ll) <= np.mean(test_ll) + 1e-6),
                        'mean_train_logloss': float(np.mean(train_ll)),
                        'mean_test_logloss': float(np.mean(test_ll)),
                    }
                )

        for model_name in ['MLP', 'CatBoost', 'NODE']:
            for scen in [5, 30]:
                conv = output['training_convergence'][model_name][str(scen)]
                chk = convergence_tail_check(conv['best_epochs'], conv['max_epochs'], conv['patience'])
                sanity.append({'name': f'convergence_tail_rule_{model_name}_n{scen}', 'passes': chk['passes_rule'], **chk})

        sanity.append(
            {
                'name': 'seed_overlap_between_scenarios_is_zero',
                'passes': bool(output['results']['seed_overlap_check']['overlap_count'] == 0),
                'overlap_count': int(output['results']['seed_overlap_check']['overlap_count']),
            }
        )

        output['sanity_checks'] = sanity

        output['warnings'].append(
            'Synthetic data give controlled conditions but external validity to real tabular datasets remains limited.'
        )

        print('[8/9] Plotting to /app/plot.png...')
        try:
            labels = ['MLP', 'CatBoost', 'NODE']
            scen5_means = [
                all_results[5]['mlp_summary']['mean_logloss'],
                all_results[5]['catboost_summary']['mean_logloss'],
                all_results[5]['node_summary']['mean_logloss'],
            ]
            scen5_std = [
                all_results[5]['mlp_summary']['std_logloss'],
                all_results[5]['catboost_summary']['std_logloss'],
                all_results[5]['node_summary']['std_logloss'],
            ]
            scen30_means = [
                all_results[30]['mlp_summary']['mean_logloss'],
                all_results[30]['catboost_summary']['mean_logloss'],
                all_results[30]['node_summary']['mean_logloss'],
            ]
            scen30_std = [
                all_results[30]['mlp_summary']['std_logloss'],
                all_results[30]['catboost_summary']['std_logloss'],
                all_results[30]['node_summary']['std_logloss'],
            ]
            pooled_means = [
                pooled_summary['MLP']['mean_logloss'],
                pooled_summary['CatBoost']['mean_logloss'],
                pooled_summary['NODE']['mean_logloss'],
            ]
            pooled_std = [
                pooled_summary['MLP']['std_logloss'],
                pooled_summary['CatBoost']['std_logloss'],
                pooled_summary['NODE']['std_logloss'],
            ]

            x = np.arange(len(labels))
            w = 0.25

            plt.figure(figsize=(10, 5))
            plt.bar(x - w, scen5_means, w, yerr=scen5_std, capsize=4, label='Scenario 5 seeds')
            plt.bar(x, scen30_means, w, yerr=scen30_std, capsize=4, label='Scenario 30 seeds')
            plt.bar(x + w, pooled_means, w, yerr=pooled_std, capsize=4, label='Pooled 35 runs')
            plt.xticks(x, labels)
            plt.ylabel('Test logloss (lower is better)')
            plt.title('CatBoost vs MLP vs NODE on synthetic small tabular data')
            plt.legend()
            plt.tight_layout()
            plt.savefig('/app/plot.png', dpi=150)
            plt.close()
        except Exception as plot_err:
            warn = f'Plot generation failed: {repr(plot_err)}'
            print('WARNING:', warn)
            output['warnings'].append(warn)

        output['runtime_seconds'] = float(time.time() - t_all)
        print('[9/9] Done.')

    except Exception as e:
        tb = traceback.format_exc()
        print('ERROR during run:\n', tb)
        output['warnings'].append(f'Execution failed: {repr(e)}')
        output['warnings'].append(tb)

    finally:
        write_json('/app/output.json', output)
        print('Wrote /app/output.json')


if __name__ == '__main__':
    main()

```
