# Eenheid 11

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
| NODE/5 | 200 | 5 | 0 | 181 |
| NODE/30 | 200 | 30 | 0 | 181 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03)", "deviations": [], "experiment": {"topic": "Gradient-boosted trees versus neural networks on small tabular datasets", "seed_scenarios": [5, 30], "global_seed": 123, "mlp_config": {"architecture": [32, 16], "activation": "ReLU", "optimizer": "Adam", "learning_rate": 0.001, "weight_decay": 0.0, "batch_size": 64, "max_epochs": 120, "early_stopping_patience": 15}, "catboost_config": {"iterations": 500, "learning_rate": 0.05, "depth": 6, "l2_leaf_reg": 3.0, "early_stopping_rounds": 40}, "node_config": {"implementation": "custom_pytorch_differentiable_oblivious_ensemble", "num_trees": 32, "depth": 6, "optimizer": "Adam", "learning_rate": 0.01, "weight_decay": 0.0, "batch_size": 64, "max_epochs": 200, "early_stopping_patience": 20, "selection": "softmax feature selectors", "gates": "sigmoid with learnable thresholds and temperatures"}, "multiple_comparison_correction": "Holm", "primary_metric": "test_logloss"}, "results": {"scenario_5": {"status": "completed", "seeds": [1000, "... (4 van 5 items weggelaten; mean=1002.0, min=1000, max=1004)"], "mlp_runs": [{"test_logloss": 0.244, "train_logloss": 0.143, "test_accuracy": 0.903, "train_accuracy": 0.959, "best_epoch": 50, "epochs_ran": 65, "first_val_logloss": 0.691, "best_val_logloss": 0.255, "val_improvement": 0.436, "runtime_seconds": 0.813}, "... (4 van 5 items weggelaten)"], "catboost_runs": [{"test_logloss": 0.225, "train_logloss": 0.037, "test_accuracy": 0.907, "train_accuracy": 1.0, "best_epoch": 301, "epochs_ran": 301, "first_val_logloss": 0.668, "best_val_logloss": 0.259, "val_improvement": 0.41, "runtime_seconds": 1.501}, "... (4 van 5 items weggelaten)"], "node_runs": [{"test_logloss": 0.22, "train_logloss": 0.122, "test_accuracy": 0.917, "train_accuracy": 0.97, "best_epoch": 122, "epochs_ran": 142, "first_val_logloss": 0.686, "best_val_logloss": 0.239, "val_improvement": 0.447, "runtime_seconds": 16.775}, "... (4 van 5 items weggelaten)"], "mlp_summary": {"mean_logloss": 0.247, "std_logloss": 0.015, "mean_accuracy": 0.906, "std_accuracy": 0.006, "mean_train_logloss": 0.147}, "catboost_summary": {"mean_logloss": 0.23, "std_logloss": 0.004, "mean_accuracy": 0.911, "std_accuracy": 0.004, "mean_train_logloss": 0.038}, "node_summary": {"mean_logloss": 0.228, "std_logloss": 0.008, "mean_accuracy": 0.914, "std_accuracy": 0.009, "mean_train_logloss": 0.126}, "pairwise_logloss_tests": {"alpha": 0.05, "raw": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "t_statistic": -2.343, "p_value": 0.079, "mean_difference": -0.017, "direction_interpretation": "negative_favors_first_model_for_logloss"}, "... (2 van 3 items weggelaten)"], "holm_corrected": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "t_statistic": -2.343, "p_value": 0.079, "mean_difference": -0.017, "direction_interpretation": "negative_favors_first_model_for_logloss", "holm_adjusted_p_value": 0.158, "holm_threshold_for_rank": 0.025, "reject_null_at_family_alpha_0_05": false}, "... (2 van 3 items weggelaten)"]}}, "scenario_30": {"status": "completed", "seeds": [1000, "... (29 van 30 items weggelaten; mean=1014.5, min=1000, max=1029)"], "mlp_runs": [{"test_logloss": 0.268, "train_logloss": 0.134, "test_accuracy": 0.9, "train_accuracy": 0.96, "best_epoch": 59, "epochs_ran": 74, "first_val_logloss": 0.672, "best_val_logloss": 0.247, "val_improvement": 0.425, "runtime_seconds": 1.016}, "... (29 van 30 items weggelaten)"], "catboost_runs": [{"test_logloss": 0.225, "train_logloss": 0.037, "test_accuracy": 0.907, "train_accuracy": 1.0, "best_epoch": 301, "epochs_ran": 301, "first_val_logloss": 0.668, "best_val_logloss": 0.259, "val_improvement": 0.41, "runtime_seconds": 1.609}, "... (29 van 30 items weggelaten)"], "node_runs": [{"test_logloss": 0.215, "train_logloss": 0.123, "test_accuracy": 0.927, "train_accuracy": 0.963, "best_epoch": 123, "epochs_ran": 143, "first_val_logloss": 0.686, "best_val_logloss": 0.232, "val_improvement": 0.454, "runtime_seconds": 29.526}, "... (29 van 30 items weggelaten)"], "mlp_summary": {"mean_logloss": 0.247, "std_logloss": 0.018, "mean_accuracy": 0.907, "std_accuracy": 0.009, "mean_train_logloss": 0.143}, "catboost_summary": {"mean_logloss": 0.233, "std_logloss": 0.005, "mean_accuracy": 0.911, "std_accuracy": 0.006, "mean_train_logloss": 0.042}, "node_summary": {"mean_logloss": 0.222, "std_logloss": 0.008, "mean_accuracy": 0.918, "std_accuracy": 0.007, "mean_train_logloss": 0.127}, "pairwise_logloss_tests": {"alpha": 0.05, "raw": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "t_statistic": -4.184, "p_value": 0.0, "mean_difference": -0.014, "direction_interpretation": "negative_favors_first_model_for_logloss"}, "... (2 van 3 items weggelaten)"], "holm_corrected": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "t_statistic": -4.184, "p_value": 0.0, "mean_difference": -0.014, "direction_interpretation": "negative_favors_first_model_for_logloss", "holm_adjusted_p_value": 0.0, "holm_threshold_for_rank": 0.05, "reject_null_at_family_alpha_0_05": true}, "... (2 van 3 items weggelaten)"]}}, "pooled_across_scenarios": {"n_total_runs_per_model": 35, "summaries": {"MLP": {"mean_logloss": 0.247, "std_logloss": 0.017, "mean_accuracy": 0.907, "std_accuracy": 0.009, "mean_train_logloss": 0.144}, "CatBoost": {"mean_logloss": 0.232, "std_logloss": 0.005, "mean_accuracy": 0.911, "std_accuracy": 0.006, "mean_train_logloss": 0.041}, "NODE": {"mean_logloss": 0.223, "std_logloss": 0.008, "mean_accuracy": 0.917, "std_accuracy": 0.007, "mean_train_logloss": 0.127}}, "pairwise_logloss_tests": {"alpha": 0.05, "raw": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "t_statistic": -4.779, "p_value": 0.0, "mean_difference": -0.015, "direction_interpretation": "negative_favors_first_model_for_logloss"}, "... (2 van 3 items weggelaten)"], "holm_corrected": [{"comparison": "CatBoost_minus_MLP", "metric": "test_logloss", "t_statistic": -4.779, "p_value": 0.0, "mean_difference": -0.015, "direction_interpretation": "negative_favors_first_model_for_logloss", "holm_adjusted_p_value": 0.0, "holm_threshold_for_rank": 0.05, "reject_null_at_family_alpha_0_05": true}, "... (2 van 3 items weggelaten)"]}}, "hypothesis_test": {"criterion": "NODE must have lower pooled mean test logloss and higher pooled mean test accuracy than both baselines, with Holm-significant paired t-tests on logloss for NODE-vs-MLP and NODE-vs-CatBoost", "node_better_than_mlp_and_catboost_in_mean_logloss": true, "node_better_than_mlp_and_catboost_in_mean_accuracy": true, "node_significantly_better_than_mlp_and_catboost_on_logloss": true, "supported_at_alpha_0_05": true}}, "training_convergence": {"MLP": {"5": {"max_epochs": 120, "patience": 15, "best_epochs": [50, "... (4 van 5 items weggelaten; mean=49.4, min=38, max=65)"]}, "30": {"max_epochs": 120, "patience": 15, "best_epochs": [59, "... (29 van 30 items weggelaten; mean=51.2, min=34, max=82)"]}}, "CatBoost": {"5": {"max_epochs": 500, "patience": 40, "best_epochs": [301, "... (4 van 5 items weggelaten; mean=300.6, min=258, max=347)"]}, "30": {"max_epochs": 500, "patience": 40, "best_epochs": [301, "... (29 van 30 items weggelaten; mean=288.533, min=201, max=359)"]}}, "NODE": {"5": {"max_epochs": 200, "patience": 20, "best_epochs": [122, "... (4 van 5 items weggelaten; mean=119.6, min=98, max=144)"]}, "30": {"max_epochs": 200, "patience": 20, "best_epochs": [123, "... (29 van 30 items weggelaten; mean=120.033, min=83, max=177)"]}}}, "sanity_checks": [{"name": "MLP_better_than_chance_logloss_n5", "passes": true, "mean_logloss": 0.247, "chance_logloss": 0.693}, "... (29 van 30 items weggelaten)"], "warnings": ["Synthetic data allow controlled comparison, but external validity to real-world tabular datasets is limited.", "NODE was implemented as a custom differentiable oblivious ensemble in PyTorch (NODE-like) rather than relying on a separate external package."], "runtime_seconds": 1101.532}
```

## Stdout (laatste 3000 tekens)

```
ch=60 val_logloss=0.26615 best=0.26615 bad_epochs=0
      NODE seed=1028 epoch=70 val_logloss=0.25730 best=0.25553 bad_epochs=1
      NODE seed=1028 epoch=80 val_logloss=0.25203 best=0.25203 bad_epochs=0
      NODE seed=1028 epoch=90 val_logloss=0.24856 best=0.24856 bad_epochs=0
      NODE seed=1028 epoch=100 val_logloss=0.24689 best=0.24588 bad_epochs=2
      NODE seed=1028 epoch=110 val_logloss=0.24922 best=0.24575 bad_epochs=3
      NODE seed=1028 epoch=120 val_logloss=0.24461 best=0.24451 bad_epochs=2
      NODE seed=1028 epoch=130 val_logloss=0.25133 best=0.24445 bad_epochs=9
      NODE seed=1028 epoch=140 val_logloss=0.24774 best=0.24445 bad_epochs=19
      NODE seed=1028 early stop at epoch 141 (patience 20)
      NODE done: test_logloss=0.21253, test_acc=0.9233, best_epoch=121, epochs_ran=141, t=29.73s
    Seed 1029 (30/30)
      MLP seed=1029 epoch=1 val_logloss=0.67001 best=0.67001 bad_epochs=0
      MLP seed=1029 epoch=10 val_logloss=0.35114 best=0.35114 bad_epochs=0
      MLP seed=1029 epoch=20 val_logloss=0.29484 best=0.29484 bad_epochs=0
      MLP seed=1029 epoch=30 val_logloss=0.27998 best=0.27998 bad_epochs=0
      MLP seed=1029 epoch=40 val_logloss=0.26336 best=0.26336 bad_epochs=0
      MLP seed=1029 epoch=50 val_logloss=0.25601 best=0.25304 bad_epochs=1
      MLP seed=1029 epoch=60 val_logloss=0.27137 best=0.25304 bad_epochs=11
      MLP seed=1029 early stop at epoch 64 (patience 15)
      MLP done: test_logloss=0.23801, test_acc=0.9033, best_epoch=49, epochs_ran=64, t=0.89s
      CatBoost done: test_logloss=0.23038, test_acc=0.9100, best_iter=275, trees_used=275, t=1.45s
      NODE seed=1029 epoch=1 val_logloss=0.68529 best=0.68529 bad_epochs=0
      NODE seed=1029 epoch=10 val_logloss=0.53194 best=0.53194 bad_epochs=0
      NODE seed=1029 epoch=20 val_logloss=0.50386 best=0.50386 bad_epochs=0
      NODE seed=1029 epoch=30 val_logloss=0.44717 best=0.44717 bad_epochs=0
      NODE seed=1029 epoch=40 val_logloss=0.35680 best=0.35680 bad_epochs=0
      NODE seed=1029 epoch=50 val_logloss=0.31110 best=0.31110 bad_epochs=0
      NODE seed=1029 epoch=60 val_logloss=0.29322 best=0.29322 bad_epochs=0
      NODE seed=1029 epoch=70 val_logloss=0.28119 best=0.28119 bad_epochs=0
      NODE seed=1029 epoch=80 val_logloss=0.27181 best=0.26937 bad_epochs=3
      NODE seed=1029 epoch=90 val_logloss=0.26633 best=0.26112 bad_epochs=1
      NODE seed=1029 epoch=100 val_logloss=0.25497 best=0.25497 bad_epochs=0
      NODE seed=1029 epoch=110 val_logloss=0.25686 best=0.25129 bad_epochs=9
      NODE seed=1029 epoch=120 val_logloss=0.25141 best=0.25129 bad_epochs=19
      NODE seed=1029 early stop at epoch 121 (patience 20)
      NODE done: test_logloss=0.22083, test_acc=0.9267, best_epoch=101, epochs_ran=121, t=24.19s
[5/9] Aggregating across all seeds from both scenarios...
[6/9] Hypothesis check (NODE better than both)...
[7/9] Sanity checks + convergence checks...
[8/9] Plotting core results to /app/plot.png...
[9/9] Done.
Wrote /app/output.json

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
from sklearn.metrics import log_loss, accuracy_score
from scipy.stats import ttest_rel

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

from catboost import CatBoostClassifier


def write_json(path, obj):
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2)
    os.replace(tmp_path, path)


def safe_float(x):
    try:
        return float(x)
    except Exception:
        return None


def holm_correction(pvals, alpha=0.05):
    pvals = np.asarray(pvals, dtype=float)
    m = len(pvals)
    order = np.argsort(pvals)
    adjusted = np.empty(m, dtype=float)
    thresholds = np.empty(m, dtype=float)

    running_max = 0.0
    for rank, idx in enumerate(order):
        adj = (m - rank) * pvals[idx]
        running_max = max(running_max, adj)
        adjusted[idx] = min(1.0, running_max)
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


class NODELike(nn.Module):
    """Minimal differentiable oblivious decision ensemble (NODE-like).
    Uses soft feature selection + sigmoid gates per depth and tree.
    """

    def __init__(self, in_features, num_classes=2, num_trees=32, depth=6):
        super().__init__()
        self.in_features = in_features
        self.num_classes = num_classes
        self.num_trees = num_trees
        self.depth = depth

        self.feature_logits = nn.Parameter(torch.randn(num_trees, depth, in_features) * 0.01)
        self.thresholds = nn.Parameter(torch.zeros(num_trees, depth))
        self.log_temperatures = nn.Parameter(torch.zeros(num_trees, depth))
        self.leaf_responses = nn.Parameter(torch.randn(num_trees, 2 ** depth, num_classes) * 0.05)

        leaf_idx = torch.arange(2 ** depth)
        bits = ((leaf_idx[:, None] >> torch.arange(depth)) & 1).float()
        self.register_buffer("leaf_bits", bits)

    def forward(self, x):
        selectors = torch.softmax(self.feature_logits, dim=-1)  # [T, D, F]
        selected_feats = torch.einsum("bf,tdf->btd", x, selectors)  # [B, T, D]

        temperatures = torch.exp(self.log_temperatures).clamp(0.1, 10.0)
        right_prob = torch.sigmoid((selected_feats - self.thresholds.unsqueeze(0)) * temperatures.unsqueeze(0))
        left_prob = 1.0 - right_prob

        bits = self.leaf_bits.unsqueeze(0).unsqueeze(0)  # [1,1,L,D]
        path_prob = (right_prob.unsqueeze(2) * bits + left_prob.unsqueeze(2) * (1.0 - bits)).prod(dim=-1)  # [B,T,L]

        tree_out = torch.einsum("btl,tlc->btc", path_prob, self.leaf_responses)  # [B,T,C]
        out = tree_out.mean(dim=1)  # [B,C]
        return out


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

    loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    optimizer = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    criterion = nn.CrossEntropyLoss()

    best_val = float("inf")
    best_state = None
    best_epoch = 0
    bad_epochs = 0
    first_val = None

    t0 = time.time()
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
            first_val = float(val_ll)

        if val_ll < best_val - 1e-7:
            best_val = float(val_ll)
            best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
            best_epoch = epoch
            bad_epochs = 0
        else:
            bad_epochs += 1

        if epoch == 1 or epoch % 10 == 0:
            print(f"      {model_name} seed={seed} epoch={epoch} val_logloss={val_ll:.5f} best={best_val:.5f} bad_epochs={bad_epochs}")

        if bad_epochs >= patience:
            print(f"      {model_name} seed={seed} early stop at epoch {epoch} (patience {patience})")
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
        "test_logloss": float(test_ll),
        "train_logloss": float(train_ll),
        "test_accuracy": float(accuracy_score(y_test, test_pred)),
        "train_accuracy": float(accuracy_score(y_train, train_pred)),
        "best_epoch": int(best_epoch),
        "epochs_ran": int(epoch),
        "first_val_logloss": float(first_val) if first_val is not None else None,
        "best_val_logloss": float(best_val),
        "val_improvement": float(first_val - best_val) if first_val is not None else None,
        "runtime_seconds": float(time.time() - t0),
    }


def train_catboost(seed, X_train, y_train, X_val, y_val, X_test, y_test):
    t0 = time.time()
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

    train_probs_1 = model.predict_proba(X_train)[:, 1]
    test_probs_1 = model.predict_proba(X_test)[:, 1]

    train_ll = log_loss(y_train, train_probs_1, labels=[0, 1])
    test_ll = log_loss(y_test, test_probs_1, labels=[0, 1])

    train_pred = (train_probs_1 >= 0.5).astype(np.int64)
    test_pred = (test_probs_1 >= 0.5).astype(np.int64)

    evals = model.get_evals_result()
    first_val = None
    best_val = None
    if isinstance(evals, dict) and "validation" in evals and "Logloss" in evals["validation"]:
        hist = evals["validation"]["Logloss"]
        if len(hist) > 0:
            first_val = float(hist[0])
            best_val = float(np.min(hist))

    best_iter = int(model.get_best_iteration() + 1)

    return {
        "test_logloss": float(test_ll),
        "train_logloss": float(train_ll),
        "test_accuracy": float(accuracy_score(y_test, test_pred)),
        "train_accuracy": float(accuracy_score(y_train, train_pred)),
        "best_epoch": int(best_iter),
        "epochs_ran": int(model.tree_count_),
        "first_val_logloss": first_val,
        "best_val_logloss": best_val,
        "val_improvement": (first_val - best_val) if (first_val is not None and best_val is not None) else None,
        "runtime_seconds": float(time.time() - t0),
    }


def summarize_runs(runs):
    test_ll = np.array([r["test_logloss"] for r in runs], dtype=float)
    test_acc = np.array([r["test_accuracy"] for r in runs], dtype=float)
    train_ll = np.array([r["train_logloss"] for r in runs], dtype=float)
    return {
        "mean_logloss": float(np.mean(test_ll)),
        "std_logloss": float(np.std(test_ll, ddof=1)) if len(test_ll) > 1 else 0.0,
        "mean_accuracy": float(np.mean(test_acc)),
        "std_accuracy": float(np.std(test_acc, ddof=1)) if len(test_acc) > 1 else 0.0,
        "mean_train_logloss": float(np.mean(train_ll)),
    }


def pairwise_tests_logloss(model_runs_dict, alpha=0.05):
    pairs = [
        ("CatBoost", "MLP"),
        ("NODE", "MLP"),
        ("NODE", "CatBoost"),
    ]

    raw = []
    pvals = []
    for a, b in pairs:
        arr_a = np.array([r["test_logloss"] for r in model_runs_dict[a]], dtype=float)
        arr_b = np.array([r["test_logloss"] for r in model_runs_dict[b]], dtype=float)
        t_stat, p_val = ttest_rel(arr_a, arr_b)
        diff = arr_a - arr_b
        raw.append({
            "comparison": f"{a}_minus_{b}",
            "metric": "test_logloss",
            "t_statistic": float(t_stat),
            "p_value": float(p_val),
            "mean_difference": float(np.mean(diff)),
            "direction_interpretation": "negative_favors_first_model_for_logloss" if np.mean(diff) < 0 else "positive_favors_second_model_for_logloss",
        })
        pvals.append(float(p_val))

    adjusted, thresholds, reject = holm_correction(pvals, alpha=alpha)
    corrected = []
    for i, row in enumerate(raw):
        corrected.append({
            **row,
            "holm_adjusted_p_value": float(adjusted[i]),
            "holm_threshold_for_rank": float(thresholds[i]),
            "reject_null_at_family_alpha_0_05": bool(reject[i]),
        })

    return {
        "alpha": alpha,
        "raw": raw,
        "holm_corrected": corrected,
    }


def convergence_tail_check(best_epochs, max_epochs, patience):
    tail = max(patience, int(np.ceil(0.1 * max_epochs)), 2)
    start = max_epochs - tail + 1
    frac = float(np.mean([ep >= start for ep in best_epochs])) if len(best_epochs) else 1.0
    return {
        "tail_window_size": int(tail),
        "tail_epoch_start": int(start),
        "fraction_best_in_tail": frac,
        "passes_rule": bool(frac <= 0.30),
    }


def main():
    torch.set_num_threads(2)

    output = {
        "dataset_used": "synthetisch: sklearn.make_classification(n_samples=1500, n_features=20, n_informative=10, n_redundant=5, n_classes=2, class_sep=1.0, flip_y=0.03)",
        "deviations": [],
        "experiment": {
            "topic": "Gradient-boosted trees versus neural networks on small tabular datasets",
            "seed_scenarios": [5, 30],
            "global_seed": 123,
            "mlp_config": {
                "architecture": [32, 16],
                "activation": "ReLU",
                "optimizer": "Adam",
                "learning_rate": 0.001,
                "weight_decay": 0.0001,
                "batch_size": 64,
                "max_epochs": 120,
                "early_stopping_patience": 15,
            },
            "catboost_config": {
                "iterations": 500,
                "learning_rate": 0.05,
                "depth": 6,
                "l2_leaf_reg": 3.0,
                "early_stopping_rounds": 40,
            },
            "node_config": {
                "implementation": "custom_pytorch_differentiable_oblivious_ensemble",
                "num_trees": 32,
                "depth": 6,
                "optimizer": "Adam",
                "learning_rate": 0.01,
                "weight_decay": 1e-5,
                "batch_size": 64,
                "max_epochs": 200,
                "early_stopping_patience": 20,
                "selection": "softmax feature selectors",
                "gates": "sigmoid with learnable thresholds and temperatures",
            },
            "multiple_comparison_correction": "Holm",
            "primary_metric": "test_logloss",
        },
        "results": {},
        "training_convergence": {
            "MLP": {},
            "CatBoost": {},
            "NODE": {},
        },
        "sanity_checks": [],
        "warnings": [],
    }

    write_json("/app/output.json", output)

    try:
        t_all = time.time()
        print("[1/9] Generating dataset with required make_classification parameters...")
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

        print("[2/9] Stratified train/val/test split: 60/20/20...")
        X_train, X_tmp, y_train, y_tmp = train_test_split(
            X, y, test_size=0.4, stratify=y, random_state=123
        )
        X_val, X_test, y_val, y_test = train_test_split(
            X_tmp, y_tmp, test_size=0.5, stratify=y_tmp, random_state=123
        )
        print(f"  Sizes train/val/test: {len(y_train)}/{len(y_val)}/{len(y_test)}")
        print("  Class counts:", {
            "train": np.bincount(y_train).tolist(),
            "val": np.bincount(y_val).tolist(),
            "test": np.bincount(y_test).tolist(),
        })

        print("[3/9] Standardizing features for neural models (MLP + NODE)...")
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

        scenarios = [5, 30]
        all_results = {}
        all_runs_pooled = {"MLP": [], "CatBoost": [], "NODE": []}

        print("[4/9] Running all seed scenarios for MLP, CatBoost, NODE...")
        for n_seeds in scenarios:
            seeds = [1000 + i for i in range(n_seeds)]
            print(f"  Scenario {n_seeds} seeds")

            mlp_runs = []
            cat_runs = []
            node_runs = []

            for i, seed in enumerate(seeds, start=1):
                print(f"    Seed {seed} ({i}/{n_seeds})")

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
                    model_name="MLP",
                )
                mlp_runs.append(mlp_res)
                print(f"      MLP done: test_logloss={mlp_res['test_logloss']:.5f}, test_acc={mlp_res['test_accuracy']:.4f}, best_epoch={mlp_res['best_epoch']}, epochs_ran={mlp_res['epochs_ran']}, t={mlp_res['runtime_seconds']:.2f}s")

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
                print(f"      CatBoost done: test_logloss={cat_res['test_logloss']:.5f}, test_acc={cat_res['test_accuracy']:.4f}, best_iter={cat_res['best_epoch']}, trees_used={cat_res['epochs_ran']}, t={cat_res['runtime_seconds']:.2f}s")

                node_model = NODELike(in_features=X_train_s.shape[1], num_classes=2, num_trees=32, depth=6)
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
                    lr=1e-2,
                    weight_decay=1e-5,
                    batch_size=64,
                    max_epochs=200,
                    patience=20,
                    model_name="NODE",
                )
                node_runs.append(node_res)
                print(f"      NODE done: test_logloss={node_res['test_logloss']:.5f}, test_acc={node_res['test_accuracy']:.4f}, best_epoch={node_res['best_epoch']}, epochs_ran={node_res['epochs_ran']}, t={node_res['runtime_seconds']:.2f}s")

                output["results"][f"scenario_{n_seeds}"] = {
                    "status": "running",
                    "progress": {
                        "completed": i,
                        "total": n_seeds,
                    },
                    "latest_seed": seed,
                }
                write_json("/app/output.json", output)

            all_runs_pooled["MLP"].extend(mlp_runs)
            all_runs_pooled["CatBoost"].extend(cat_runs)
            all_runs_pooled["NODE"].extend(node_runs)

            model_runs = {"MLP": mlp_runs, "CatBoost": cat_runs, "NODE": node_runs}

            all_results[n_seeds] = {
                "seeds": seeds,
                "mlp_runs": mlp_runs,
                "catboost_runs": cat_runs,
                "node_runs": node_runs,
                "mlp_summary": summarize_runs(mlp_runs),
                "catboost_summary": summarize_runs(cat_runs),
                "node_summary": summarize_runs(node_runs),
                "pairwise_logloss_tests": pairwise_tests_logloss(model_runs, alpha=0.05),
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
            output["training_convergence"]["NODE"][str(n_seeds)] = {
                "max_epochs": 200,
                "patience": 20,
                "best_epochs": [int(r["best_epoch"]) for r in node_runs],
            }

            output["results"][f"scenario_{n_seeds}"] = {
                "status": "completed",
                **all_results[n_seeds],
            }
            write_json("/app/output.json", output)

        print("[5/9] Aggregating across all seeds from both scenarios...")
        pooled_summary = {
            "MLP": summarize_runs(all_runs_pooled["MLP"]),
            "CatBoost": summarize_runs(all_runs_pooled["CatBoost"]),
            "NODE": summarize_runs(all_runs_pooled["NODE"]),
        }
        pooled_tests = pairwise_tests_logloss(all_runs_pooled, alpha=0.05)

        output["results"]["pooled_across_scenarios"] = {
            "n_total_runs_per_model": len(all_runs_pooled["MLP"]),
            "summaries": pooled_summary,
            "pairwise_logloss_tests": pooled_tests,
        }

        print("[6/9] Hypothesis check (NODE better than both)...")
        node_mean_ll = pooled_summary["NODE"]["mean_logloss"]
        node_mean_acc = pooled_summary["NODE"]["mean_accuracy"]
        mlp_mean_ll = pooled_summary["MLP"]["mean_logloss"]
        cat_mean_ll = pooled_summary["CatBoost"]["mean_logloss"]
        mlp_mean_acc = pooled_summary["MLP"]["mean_accuracy"]
        cat_mean_acc = pooled_summary["CatBoost"]["mean_accuracy"]

        holm_rows = pooled_tests["holm_corrected"]
        node_vs_mlp = next(r for r in holm_rows if r["comparison"] == "NODE_minus_MLP")
        node_vs_cat = next(r for r in holm_rows if r["comparison"] == "NODE_minus_CatBoost")

        node_better_logloss = bool((node_mean_ll < mlp_mean_ll) and (node_mean_ll < cat_mean_ll))
        node_better_accuracy = bool((node_mean_acc > mlp_mean_acc) and (node_mean_acc > cat_mean_acc))
        node_sig_better_logloss = bool(
            node_vs_mlp["reject_null_at_family_alpha_0_05"] and node_vs_cat["reject_null_at_family_alpha_0_05"]
            and node_vs_mlp["mean_difference"] < 0 and node_vs_cat["mean_difference"] < 0
        )

        hypothesis_supported = bool(node_better_logloss and node_sig_better_logloss and node_better_accuracy)

        output["results"]["hypothesis_test"] = {
            "criterion": "NODE must have lower pooled mean test logloss and higher pooled mean test accuracy than both baselines, with Holm-significant paired t-tests on logloss for NODE-vs-MLP and NODE-vs-CatBoost",
            "node_better_than_mlp_and_catboost_in_mean_logloss": node_better_logloss,
            "node_better_than_mlp_and_catboost_in_mean_accuracy": node_better_accuracy,
            "node_significantly_better_than_mlp_and_catboost_on_logloss": node_sig_better_logloss,
            "supported_at_alpha_0_05": hypothesis_supported,
        }

        print("[7/9] Sanity checks + convergence checks...")
        sanity = []
        for scen in scenarios:
            scen_key = f"scenario_{scen}"
            scen_res = output["results"][scen_key]

            for model_key, summary_key in [("MLP", "mlp_summary"), ("CatBoost", "catboost_summary"), ("NODE", "node_summary")]:
                m = scen_res[summary_key]
                sanity.append({
                    "name": f"{model_key}_better_than_chance_logloss_n{scen}",
                    "passes": bool(m["mean_logloss"] < chance_logloss),
                    "mean_logloss": float(m["mean_logloss"]),
                    "chance_logloss": float(chance_logloss),
                })
                sanity.append({
                    "name": f"{model_key}_better_than_chance_accuracy_n{scen}",
                    "passes": bool(m["mean_accuracy"] > chance_acc),
                    "mean_accuracy": float(m["mean_accuracy"]),
                    "chance_accuracy": float(chance_acc),
                })

            for model_name, run_key in [("MLP", "mlp_runs"), ("CatBoost", "catboost_runs"), ("NODE", "node_runs")]:
                improvements = [r["val_improvement"] for r in scen_res[run_key] if r["val_improvement"] is not None]
                sanity.append({
                    "name": f"{model_name}_validation_logloss_decreased_n{scen}",
                    "passes": bool(np.median(improvements) > 0),
                    "median_val_improvement": float(np.median(improvements)) if len(improvements) else None,
                })

                train_ll = np.array([r["train_logloss"] for r in scen_res[run_key]], dtype=float)
                test_ll = np.array([r["test_logloss"] for r in scen_res[run_key]], dtype=float)
                sanity.append({
                    "name": f"{model_name}_train_logloss_not_worse_than_test_n{scen}",
                    "passes": bool(np.mean(train_ll) <= np.mean(test_ll) + 1e-6),
                    "mean_train_logloss": float(np.mean(train_ll)),
                    "mean_test_logloss": float(np.mean(test_ll)),
                })

        for model_name, max_ep, pat in [("MLP", 120, 15), ("CatBoost", 500, 40), ("NODE", 200, 20)]:
            for scen in scenarios:
                best_epochs = output["training_convergence"][model_name][str(scen)]["best_epochs"]
                chk = convergence_tail_check(best_epochs, max_ep, pat)
                sanity.append({
                    "name": f"convergence_tail_rule_{model_name}_n{scen}",
                    "passes": chk["passes_rule"],
                    **chk,
                })

        output["sanity_checks"] = sanity

        output["warnings"].append(
            "Synthetic data allow controlled comparison, but external validity to real-world tabular datasets is limited."
        )
        output["warnings"].append(
            "NODE was implemented as a custom differentiable oblivious ensemble in PyTorch (NODE-like) rather than relying on a separate external package."
        )

        print("[8/9] Plotting core results to /app/plot.png...")
        try:
            labels = ["MLP", "CatBoost", "NODE"]
            scen5_means = [
                all_results[5]["mlp_summary"]["mean_logloss"],
                all_results[5]["catboost_summary"]["mean_logloss"],
                all_results[5]["node_summary"]["mean_logloss"],
            ]
            scen5_std = [
                all_results[5]["mlp_summary"]["std_logloss"],
                all_results[5]["catboost_summary"]["std_logloss"],
                all_results[5]["node_summary"]["std_logloss"],
            ]
            scen30_means = [
                all_results[30]["mlp_summary"]["mean_logloss"],
                all_results[30]["catboost_summary"]["mean_logloss"],
                all_results[30]["node_summary"]["mean_logloss"],
            ]
            scen30_std = [
                all_results[30]["mlp_summary"]["std_logloss"],
                all_results[30]["catboost_summary"]["std_logloss"],
                all_results[30]["node_summary"]["std_logloss"],
            ]
            pooled_means = [
                pooled_summary["MLP"]["mean_logloss"],
                pooled_summary["CatBoost"]["mean_logloss"],
                pooled_summary["NODE"]["mean_logloss"],
            ]
            pooled_std = [
                pooled_summary["MLP"]["std_logloss"],
                pooled_summary["CatBoost"]["std_logloss"],
                pooled_summary["NODE"]["std_logloss"],
            ]

            x = np.arange(len(labels))
            w = 0.25

            plt.figure(figsize=(10, 5))
            plt.bar(x - w, scen5_means, w, yerr=scen5_std, capsize=4, label="5 seeds")
            plt.bar(x, scen30_means, w, yerr=scen30_std, capsize=4, label="30 seeds")
            plt.bar(x + w, pooled_means, w, yerr=pooled_std, capsize=4, label="Pooled (35)")
            plt.xticks(x, labels)
            plt.ylabel("Test logloss (lower is better)")
            plt.title("MLP vs CatBoost vs NODE-like on synthetic tabular data")
            plt.legend()
            plt.tight_layout()
            plt.savefig("/app/plot.png", dpi=150)
            plt.close()
        except Exception as plot_err:
            warn = f"Plot generation failed: {repr(plot_err)}"
            print("WARNING:", warn)
            output["warnings"].append(warn)

        output["runtime_seconds"] = float(time.time() - t_all)
        print("[9/9] Done.")

    except Exception as e:
        tb = traceback.format_exc()
        print("ERROR during run:\n", tb)
        output["warnings"].append(f"Execution failed: {repr(e)}")
        output["warnings"].append(tb)

    finally:
        write_json("/app/output.json", output)
        print("Wrote /app/output.json")


if __name__ == "__main__":
    main()

```
