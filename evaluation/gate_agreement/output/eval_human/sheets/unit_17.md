# Eenheid 17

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
| catboost | 2000 | 5 | 0 | 1801 |
| mlp | 300 | 5 | 0 | 271 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: OpenML ionosphere (version 1)", "experiment": {"research_question": "Does CatBoost achieve a lower logloss compared to well-tuned MLPs on small tabular datasets?", "seeds": [0, 1, "... (3 van 5 items weggelaten; mean=2.0, min=0, max=4)"], "split": "train 70% / val 15% / test 15% (stratified)", "cv_folds": 5, "catboost_grid_size": 8, "mlp_grid_size": 12, "catboost_max_iterations": 2000, "catboost_patience": 40, "mlp_max_epochs": 300, "mlp_patience": 30}, "step1_dataset_verification": {"platform_checked": "OpenML", "dataset_name": "ionosphere", "n_samples": 351, "n_features": 34, "meets_small_criteria": true, "class_distribution": {"0": 126, "1": 225}, "message": "OpenML dataset 'ionosphere' fetched successfully"}, "cv_logs": {"catboost": {"0": {"grid_results": [{"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "fold_val_loglosses": [0.087, 0.321, "... (3 van 5 items weggelaten; mean=0.177, min=0.06, max=0.321)"], "mean_val_logloss": 0.177}, {"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 3}, "fold_val_loglosses": [0.083, 0.33, "... (3 van 5 items weggelaten; mean=0.187, min=0.07, max=0.33)"], "mean_val_logloss": 0.187}, "... (6 van 8 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": [0.087, 0.321, "... (3 van 5 items weggelaten; mean=0.177, min=0.06, max=0.321)"], "selected_cv_mean_logloss": 0.177}, "1": {"grid_results": [{"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "fold_val_loglosses": [0.211, 0.075, "... (3 van 5 items weggelaten; mean=0.157, min=0.075, max=0.239)"], "mean_val_logloss": 0.157}, {"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 3}, "fold_val_loglosses": [0.217, 0.08, "... (3 van 5 items weggelaten; mean=0.164, min=0.08, max=0.257)"], "mean_val_logloss": 0.164}, "... (6 van 8 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 3}, "selected_fold_val_loglosses": [0.194, 0.069, "... (3 van 5 items weggelaten; mean=0.153, min=0.069, max=0.25)"], "selected_cv_mean_logloss": 0.153}, "2": {"grid_results": [{"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "fold_val_loglosses": [0.313, 0.261, "... (3 van 5 items weggelaten; mean=0.196, min=0.073, max=0.313)"], "mean_val_logloss": 0.196}, {"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 3}, "fold_val_loglosses": [0.314, 0.259, "... (3 van 5 items weggelaten; mean=0.204, min=0.091, max=0.314)"], "mean_val_logloss": 0.204}, "... (6 van 8 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": [0.283, 0.221, "... (3 van 5 items weggelaten; mean=0.191, min=0.087, max=0.283)"], "selected_cv_mean_logloss": 0.191}, "3": {"grid_results": [{"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "fold_val_loglosses": [0.224, 0.376, "... (3 van 5 items weggelaten; mean=0.19, min=0.083, max=0.376)"], "mean_val_logloss": 0.19}, {"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 3}, "fold_val_loglosses": [0.231, 0.378, "... (3 van 5 items weggelaten; mean=0.198, min=0.084, max=0.378)"], "mean_val_logloss": 0.198}, "... (6 van 8 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": [0.235, 0.347, "... (3 van 5 items weggelaten; mean=0.181, min=0.086, max=0.347)"], "selected_cv_mean_logloss": 0.181}, "4": {"grid_results": [{"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 1}, "fold_val_loglosses": [0.219, 0.118, "... (3 van 5 items weggelaten; mean=0.167, min=0.108, max=0.219)"], "mean_val_logloss": 0.167}, {"params": {"depth": 4, "learning_rate": 0.03, "l2_leaf_reg": 3}, "fold_val_loglosses": [0.252, 0.138, "... (3 van 5 items weggelaten; mean=0.18, min=0.116, max=0.252)"], "mean_val_logloss": 0.18}, "... (6 van 8 items weggelaten)"], "selected_params": {"depth": 4, "learning_rate": 0.1, "l2_leaf_reg": 1}, "selected_fold_val_loglosses": [0.243, 0.119, "... (3 van 5 items weggelaten; mean=0.167, min=0.09, max=0.243)"], "selected_cv_mean_logloss": 0.167}}, "mlp": {"0": {"grid_results": [{"params": {"hidden": [64], "lr": 0.001, "batch_size": 16, "dropout": 0.0}, "fold_val_loglosses": [0.126, 0.361, "... (3 van 5 items weggelaten; mean=0.176, min=0.047, max=0.361)"], "mean_val_logloss": 0.176}, {"params": {"hidden": [64], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "fold_val_loglosses": [0.126, 0.352, "... (3 van 5 items weggelaten; mean=0.187, min=0.111, max=0.352)"], "mean_val_logloss": 0.187}, "... (10 van 12 items weggelaten)"], "selected_params": {"hidden": [128], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": [0.151, 0.351, "... (3 van 5 items weggelaten; mean=0.159, min=0.021, max=0.351)"], "selected_cv_mean_logloss": 0.159}, "1": {"grid_results": [{"params": {"hidden": [64], "lr": 0.001, "batch_size": 16, "dropout": 0.0}, "fold_val_loglosses": [0.137, 0.22, "... (3 van 5 items weggelaten; mean=0.159, min=0.055, max=0.243)"], "mean_val_logloss": 0.159}, {"params": {"hidden": [64], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "fold_val_loglosses": [0.146, 0.202, "... (3 van 5 items weggelaten; mean=0.159, min=0.055, max=0.251)"], "mean_val_logloss": 0.159}, "... (10 van 12 items weggelaten)"], "selected_params": {"hidden": [64, 32], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": [0.163, 0.113, "... (3 van 5 items weggelaten; mean=0.13, min=0.034, max=0.216)"], "selected_cv_mean_logloss": 0.13}, "2": {"grid_results": [{"params": {"hidden": [64], "lr": 0.001, "batch_size": 16, "dropout": 0.0}, "fold_val_loglosses": [0.229, 0.18, "... (3 van 5 items weggelaten; mean=0.212, min=0.18, max=0.237)"], "mean_val_logloss": 0.212}, {"params": {"hidden": [64], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "fold_val_loglosses": [0.217, 0.182, "... (3 van 5 items weggelaten; mean=0.205, min=0.182, max=0.225)"], "mean_val_logloss": 0.205}, "... (10 van 12 items weggelaten)"], "selected_params": {"hidden": [64, 32], "lr": 0.003, "batch_size": 16, "dropout": 0.0}, "selected_fold_val_loglosses": [0.213, 0.11, "... (3 van 5 items weggelaten; mean=0.159, min=0.11, max=0.213)"], "selected_cv_mean_logloss": 0.159}, "3": {"grid_results": [{"params": {"hidden": [64], "lr": 0.001, "batch_size": 16, "dropout": 0.0}, "fold_val_loglosses": [0.2, 0.578, "... (3 van 5 items weggelaten; mean=0.237, min=0.064, max=0.578)"], "mean_val_logloss": 0.237}, {"params": {"hidden": [64], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "fold_val_loglosses": [0.2, 0.583, "... (3 van 5 items weggelaten; mean=0.233, min=0.053, max=0.583)"], "mean_val_logloss": 0.233}, "... (10 van 12 items weggelaten)"], "selected_params": {"hidden": [128], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": [0.207, 0.514, "... (3 van 5 items weggelaten; mean=0.208, min=0.056, max=0.514)"], "selected_cv_mean_logloss": 0.208}, "4": {"grid_results": [{"params": {"hidden": [64], "lr": 0.001, "batch_size": 16, "dropout": 0.0}, "fold_val_loglosses": [0.185, 0.211, "... (3 van 5 items weggelaten; mean=0.178, min=0.102, max=0.261)"], "mean_val_logloss": 0.178}, {"params": {"hidden": [64], "lr": 0.001, "batch_size": 32, "dropout": 0.0}, "fold_val_loglosses": [0.187, 0.219, "... (3 van 5 items weggelaten; mean=0.183, min=0.107, max=0.264)"], "mean_val_logloss": 0.183}, "... (10 van 12 items weggelaten)"], "selected_params": {"hidden": [64, 32], "lr": 0.003, "batch_size": 32, "dropout": 0.0}, "selected_fold_val_loglosses": [0.205, 0.14, "... (3 van 5 items weggelaten; mean=0.15, min=0.088, max=0.205)"], "selected_cv_mean_logloss": 0.15}}}, "per_seed_test_logloss": {"catboost": {"0": 0.144, "1": 0.159, "2": 0.173, "3": 0.162, "4": 0.202}, "mlp": {"0": 0.189, "1": 0.15, "2": 0.156, "3": 0.192, "4": 0.184}}, "summary": {"catboost_mean_logloss": 0.168, "catboost_std_logloss": 0.022, "mlp_mean_logloss": 0.174, "mlp_std_logloss": 0.02, "hypothesis_supported": true, "n_seeds": 5}, "statistical_test": {"test": "paired_t_test", "comparison": "MLP logloss vs CatBoost logloss (paired by seed)", "t_statistic": 0.479, "p_value_raw": 0.657, "bonferroni_factor": 1, "p_value_corrected": 0.657, "alpha": 0.05, "significant": false, "mean_difference_mlp_minus_catboost": 0.006, "difference_95ci": [-0.031, 0.043], "interpretation": "Positive mean difference indicates lower (better) CatBoost logloss."}, "sanity_checks": [{"name": "catboost_train_vs_trivial_guessing", "passes": true, "avg_catboost_train_logloss": 0.053, "baseline_val_logloss": 0.653}, {"name": "mlp_train_vs_trivial_guessing", "passes": true, "avg_mlp_train_logloss": 0.124, "baseline_val_logloss": 0.653}, {"name": "test_not_better_than_train_overfit_guard", "passes": true, "cat_train_mean": 0.053, "cat_test_mean": 0.168, "mlp_train_mean": 0.124, "mlp_test_mean": 0.174}], "training_convergence": {"catboost": {"max_epochs": 2000, "patience": 40, "best_epochs": [172, 73, "... (3 van 5 items weggelaten; mean=73.8, min=30, max=172)"]}, "mlp": {"max_epochs": 300, "patience": 30, "best_epochs": [4, 17, "... (3 van 5 items weggelaten; mean=8.4, min=4, max=17)"]}}, "deviations": [], "warnings": ["Plot generation failed: TypeError(\"Axes.boxplot() got an unexpected keyword argument 'labels'\")"], "runtime_seconds": 335.518}
```

## Stdout (laatste 3000 tekens)

```
e=0.6502 val_logloss=0.5308 best=0.5308
      [seed=4 fold=3] epoch=25 train_bce=0.0024 val_logloss=0.1421 best=0.1342
    fold 3: best_val_logloss=0.1342, best_epoch=14
      [seed=4 fold=4] epoch=1 train_bce=0.6415 val_logloss=0.5349 best=0.5349
      [seed=4 fold=4] epoch=25 train_bce=0.0060 val_logloss=0.1967 best=0.1136
    fold 4: best_val_logloss=0.1136, best_epoch=9
      [seed=4 fold=5] epoch=1 train_bce=0.6628 val_logloss=0.5692 best=0.5692
      [seed=4 fold=5] epoch=25 train_bce=0.0032 val_logloss=0.3881 best=0.1905
    fold 5: best_val_logloss=0.1905, best_epoch=11
[Seed 4] MLP grid 12/12 params={'hidden': (64, 32), 'lr': 0.003, 'batch_size': 32, 'dropout': 0.0}
      [seed=4 fold=1] epoch=1 train_bce=0.6726 val_logloss=0.6057 best=0.6057
      [seed=4 fold=1] epoch=25 train_bce=0.0046 val_logloss=0.2228 best=0.2053
      [seed=4 fold=1] epoch=50 train_bce=0.0017 val_logloss=0.2694 best=0.2053
    fold 1: best_val_logloss=0.2053, best_epoch=20
      [seed=4 fold=2] epoch=1 train_bce=0.6917 val_logloss=0.6179 best=0.6179
      [seed=4 fold=2] epoch=25 train_bce=0.0077 val_logloss=0.1903 best=0.1397
    fold 2: best_val_logloss=0.1397, best_epoch=12
      [seed=4 fold=3] epoch=1 train_bce=0.6767 val_logloss=0.6012 best=0.6012
      [seed=4 fold=3] epoch=25 train_bce=0.0181 val_logloss=0.0883 best=0.0883
      [seed=4 fold=3] epoch=50 train_bce=0.0016 val_logloss=0.1989 best=0.0883
    fold 3: best_val_logloss=0.0883, best_epoch=25
      [seed=4 fold=4] epoch=1 train_bce=0.6727 val_logloss=0.6083 best=0.6083
      [seed=4 fold=4] epoch=25 train_bce=0.0255 val_logloss=0.1947 best=0.1324
    fold 4: best_val_logloss=0.1324, best_epoch=12
      [seed=4 fold=5] epoch=1 train_bce=0.6847 val_logloss=0.6287 best=0.6287
      [seed=4 fold=5] epoch=25 train_bce=0.0092 val_logloss=0.3419 best=0.1826
    fold 5: best_val_logloss=0.1826, best_epoch=12
[Seed 4] Best MLP params={'hidden': (64, 32), 'lr': 0.003, 'batch_size': 32, 'dropout': 0.0}, cv_mean_logloss=0.1497
      [seed=4 final] epoch=1 train_bce=0.6846 val_logloss=0.6060 best=0.6060
      [seed=4 final] epoch=25 train_bce=0.0034 val_logloss=0.9682 best=0.3528
[Seed 4] MLP final: train_logloss=0.1516, test_logloss=0.1838, best_epoch=6

Experiment completed.
{
  "catboost_mean_logloss": 0.167978615325075,
  "catboost_std_logloss": 0.021597222140922665,
  "mlp_mean_logloss": 0.17433427572250365,
  "mlp_std_logloss": 0.019779973548808727,
  "hypothesis_supported": true,
  "n_seeds": 5
}
{
  "test": "paired_t_test",
  "comparison": "MLP logloss vs CatBoost logloss (paired by seed)",
  "t_statistic": 0.47856539986863217,
  "p_value_raw": 0.6572314206183564,
  "bonferroni_factor": 1,
  "p_value_corrected": 0.6572314206183564,
  "alpha": 0.05,
  "significant": false,
  "mean_difference_mlp_minus_catboost": 0.006355660397428681,
  "difference_95ci": [
    -0.030517340044275316,
    0.043228660839132675
  ],
  "interpretation": "Positive mean difference indicates lower (better) CatBoost logloss."
}

```

## Code

```python
import json, os, time, traceback
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

from sklearn.datasets import fetch_openml, make_classification
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import log_loss

from catboost import CatBoostClassifier

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

# ---------- Global settings ----------
torch.set_num_threads(2)
np.random.seed(0)

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"

SEEDS = [0, 1, 2, 3, 4]
N_SPLITS_CV = 5

CAT_GRID = [
    {"depth": d, "learning_rate": lr, "l2_leaf_reg": l2}
    for d in [4, 6]
    for lr in [0.03, 0.1]
    for l2 in [1, 3]
]
CAT_MAX_ITERS = 2000
CAT_PATIENCE = 40

MLP_GRID = [
    {"hidden": h, "lr": lr, "batch_size": bs, "dropout": dr}
    for h in [(64,), (128,), (64, 32)]
    for lr in [1e-3, 3e-3]
    for bs in [16, 32]
    for dr in [0.0]
]
MLP_MAX_EPOCHS = 300
MLP_PATIENCE = 30


# ---------- Utility ----------
def safe_float(x):
    return float(x) if x is not None else None


def write_json(payload):
    with open(OUTPUT_PATH, "w") as f:
        json.dump(payload, f, indent=2)


def maybe_plot(cat_losses, mlp_losses, warnings):
    try:
        if len(cat_losses) == 0 or len(mlp_losses) == 0:
            warnings.append("Plot skipped: missing losses.")
            return
        fig, ax = plt.subplots(figsize=(7, 5))
        data = [cat_losses, mlp_losses]
        ax.boxplot(data, labels=["CatBoost", "MLP"], showmeans=True)
        for i, vals in enumerate(data, start=1):
            ax.scatter(np.full(len(vals), i) + np.linspace(-0.05, 0.05, len(vals)), vals, alpha=0.8)
        ax.set_ylabel("Test Logloss")
        ax.set_title("CatBoost vs MLP on OpenML Ionosphere (5 seeds)")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(PLOT_PATH, dpi=150)
        plt.close(fig)
    except Exception as e:
        warnings.append(f"Plot generation failed: {repr(e)}")


# ---------- MLP ----------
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
        train_losses.append(mean_train_loss)

        model.eval()
        with torch.no_grad():
            val_logits = model(Xva_t).cpu().numpy()
            val_probs = 1.0 / (1.0 + np.exp(-val_logits))
        val_ll = log_loss(y_va, val_probs, labels=[0, 1])
        val_losses.append(val_ll)

        if val_ll < best_val - 1e-6:
            best_val = val_ll
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            best_epoch = epoch
            bad_epochs = 0
        else:
            bad_epochs += 1

        if epoch % 25 == 0 or epoch == 1:
            print(f"{verbose_prefix} epoch={epoch} train_bce={mean_train_loss:.4f} val_logloss={val_ll:.4f} best={best_val:.4f}")

        if bad_epochs >= patience:
            break

    if best_state is not None:
        model.load_state_dict(best_state)

    # Final train/val predictions with best model
    model.eval()
    with torch.no_grad():
        tr_logits = model(Xtr_t).cpu().numpy()
        va_logits = model(Xva_t).cpu().numpy()
    tr_probs = 1.0 / (1.0 + np.exp(-tr_logits))
    va_probs = 1.0 / (1.0 + np.exp(-va_logits))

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
    probs = 1.0 / (1.0 + np.exp(-logits))
    return probs


# ---------- Main ----------
def main():
    t0 = time.time()

    result = {
        "dataset_used": None,
        "experiment": {
            "research_question": "Does CatBoost achieve a lower logloss compared to well-tuned MLPs on small tabular datasets?",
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
        "step1_dataset_verification": {},
        "cv_logs": {"catboost": {}, "mlp": {}},
        "per_seed_test_logloss": {"catboost": {}, "mlp": {}},
        "summary": {},
        "statistical_test": {},
        "sanity_checks": [],
        "training_convergence": {},
        "deviations": [],
        "warnings": [],
    }

    write_json(result)

    # Step 1: verify small tabular dataset availability on OpenML/UCI-style source
    print("[Step 1] Fetching OpenML dataset for verification and use...")
    try:
        X_df, y_ser = fetch_openml(name="ionosphere", version=1, as_frame=True, parser="auto", return_X_y=True)
        availability_msg = "OpenML dataset 'ionosphere' fetched successfully"
        source = "OpenML"
    except Exception as e:
        print("OpenML fetch failed, fallback to synthetic dataset.")
        result["warnings"].append(f"OpenML fetch failed: {repr(e)}")
        X_np, y_np = make_classification(
            n_samples=2000,
            n_features=20,
            n_informative=12,
            n_redundant=4,
            n_classes=2,
            class_sep=1.2,
            random_state=42,
        )
        X_df = None
        y_ser = None
        source = "synthetic"
        availability_msg = "OpenML fetch failed; synthetic fallback generated"

    if source == "OpenML":
        X = X_df.to_numpy().astype(np.float32)
        le = LabelEncoder()
        y = le.fit_transform(y_ser.astype(str).to_numpy())
        result["dataset_used"] = "echt: OpenML ionosphere (version 1)"
        result["step1_dataset_verification"] = {
            "platform_checked": "OpenML",
            "dataset_name": "ionosphere",
            "n_samples": int(X.shape[0]),
            "n_features": int(X.shape[1]),
            "meets_small_criteria": bool(X.shape[0] < 10000 and X.shape[1] < 50),
            "class_distribution": {str(k): int(v) for k, v in zip(*np.unique(y, return_counts=True))},
            "message": availability_msg,
        }
    else:
        X = X_np.astype(np.float32)
        y = y_np.astype(int)
        result["dataset_used"] = "synthetisch: sklearn.make_classification(n=2000, d=20) door mislukte OpenML-toegang"
        result["step1_dataset_verification"] = {
            "platform_checked": "OpenML",
            "dataset_name": "ionosphere (attempted)",
            "n_samples": int(X.shape[0]),
            "n_features": int(X.shape[1]),
            "meets_small_criteria": bool(X.shape[0] < 10000 and X.shape[1] < 50),
            "class_distribution": {str(k): int(v) for k, v in zip(*np.unique(y, return_counts=True))},
            "message": availability_msg,
        }
        result["deviations"].append({
            "spec_step": "Step 2 (real-world dataset)",
            "done_instead": "Used synthetic classification dataset",
            "reason": "OpenML data retrieval failed at runtime",
        })

    write_json(result)

    # Step 2 split 70/15/15 stratified
    print("[Step 2] Building train/validation/test split...")
    X_train_val, X_test, y_train_val, y_test = train_test_split(
        X, y, test_size=0.15, random_state=42, stratify=y
    )
    val_ratio_of_trainval = 0.15 / 0.85
    X_train, X_val, y_train, y_val = train_test_split(
        X_train_val, y_train_val, test_size=val_ratio_of_trainval, random_state=42, stratify=y_train_val
    )
    print(f"Split sizes -> train={len(X_train)}, val={len(X_val)}, test={len(X_test)}")

    # Baseline (trivial guessing using train prior)
    p1 = np.mean(y_train)
    p1 = np.clip(p1, 1e-6, 1 - 1e-6)
    baseline_val = log_loss(y_val, np.full_like(y_val, fill_value=p1, dtype=float), labels=[0, 1])
    baseline_test = log_loss(y_test, np.full_like(y_test, fill_value=p1, dtype=float), labels=[0, 1])
    print(f"Baseline prior logloss -> val={baseline_val:.4f}, test={baseline_test:.4f}")

    cat_seed_test_losses = []
    mlp_seed_test_losses = []

    cat_best_epochs = []
    mlp_best_epochs = []

    cat_train_losses = []
    mlp_train_losses = []

    # For each seed: CV tuning + final fit
    for seed in SEEDS:
        print("\n" + "=" * 70)
        print(f"[Seed {seed}] starting")

        # ----- Step 3 CatBoost CV tuning -----
        cv_cat_records = []
        skf = StratifiedKFold(n_splits=N_SPLITS_CV, shuffle=True, random_state=seed)

        best_cat_score = float("inf")
        best_cat_params = None
        best_cat_fold_losses = None

        for i, params in enumerate(CAT_GRID, start=1):
            fold_losses = []
            print(f"[Seed {seed}] CatBoost grid {i}/{len(CAT_GRID)} params={params}")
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
                print(f"    fold {fold_idx}: val_logloss={ll:.4f}, best_iter={model.get_best_iteration()}")

            mean_ll = float(np.mean(fold_losses))
            cv_cat_records.append({
                "params": params,
                "fold_val_loglosses": fold_losses,
                "mean_val_logloss": mean_ll,
            })
            if mean_ll < best_cat_score:
                best_cat_score = mean_ll
                best_cat_params = params
                best_cat_fold_losses = fold_losses

        print(f"[Seed {seed}] Best CatBoost params={best_cat_params}, cv_mean_logloss={best_cat_score:.4f}")

        # Final CatBoost training with fixed validation split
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

        cat_train_losses.append(float(cat_train_ll))
        cat_seed_test_losses.append(float(cat_test_ll))
        cat_best_epochs.append(int(cat_final.get_best_iteration() + 1))

        result["cv_logs"]["catboost"][str(seed)] = {
            "grid_results": cv_cat_records,
            "selected_params": best_cat_params,
            "selected_fold_val_loglosses": best_cat_fold_losses,
            "selected_cv_mean_logloss": best_cat_score,
        }
        result["per_seed_test_logloss"]["catboost"][str(seed)] = float(cat_test_ll)

        print(f"[Seed {seed}] CatBoost final: train_logloss={cat_train_ll:.4f}, test_logloss={cat_test_ll:.4f}, best_iter={cat_best_epochs[-1]}")

        # ----- Step 4 MLP CV tuning -----
        cv_mlp_records = []
        best_mlp_score = float("inf")
        best_mlp_params = None
        best_mlp_fold_losses = None

        for i, params in enumerate(MLP_GRID, start=1):
            fold_losses = []
            print(f"[Seed {seed}] MLP grid {i}/{len(MLP_GRID)} params={params}")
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
                    verbose_prefix=f"      [seed={seed} fold={fold_idx}]"
                )
                fold_losses.append(float(fold_out["best_val_logloss"]))
                print(f"    fold {fold_idx}: best_val_logloss={fold_out['best_val_logloss']:.4f}, best_epoch={fold_out['best_epoch']}")

            mean_ll = float(np.mean(fold_losses))
            cv_mlp_records.append({
                "params": {
                    "hidden": list(params["hidden"]),
                    "lr": params["lr"],
                    "batch_size": params["batch_size"],
                    "dropout": params["dropout"],
                },
                "fold_val_loglosses": fold_losses,
                "mean_val_logloss": mean_ll,
            })
            if mean_ll < best_mlp_score:
                best_mlp_score = mean_ll
                best_mlp_params = params
                best_mlp_fold_losses = fold_losses

        print(f"[Seed {seed}] Best MLP params={best_mlp_params}, cv_mean_logloss={best_mlp_score:.4f}")

        # Final MLP training on fixed validation split
        mlp_final = train_mlp_once(
            X_train,
            y_train,
            X_val,
            y_val,
            params=best_mlp_params,
            seed=seed,
            max_epochs=MLP_MAX_EPOCHS,
            patience=MLP_PATIENCE,
            verbose_prefix=f"      [seed={seed} final]"
        )
        mlp_test_probs = predict_mlp(mlp_final["model"], mlp_final["scaler"], X_test)
        mlp_test_ll = log_loss(y_test, mlp_test_probs, labels=[0, 1])

        mlp_train_losses.append(float(mlp_final["train_logloss"]))
        mlp_seed_test_losses.append(float(mlp_test_ll))
        mlp_best_epochs.append(int(mlp_final["best_epoch"]))

        result["cv_logs"]["mlp"][str(seed)] = {
            "grid_results": cv_mlp_records,
            "selected_params": {
                "hidden": list(best_mlp_params["hidden"]),
                "lr": best_mlp_params["lr"],
                "batch_size": best_mlp_params["batch_size"],
                "dropout": best_mlp_params["dropout"],
            },
            "selected_fold_val_loglosses": best_mlp_fold_losses,
            "selected_cv_mean_logloss": best_mlp_score,
        }
        result["per_seed_test_logloss"]["mlp"][str(seed)] = float(mlp_test_ll)

        print(f"[Seed {seed}] MLP final: train_logloss={mlp_final['train_logloss']:.4f}, test_logloss={mlp_test_ll:.4f}, best_epoch={mlp_final['best_epoch']}")

        # Intermediate save after each seed
        write_json(result)

    # Step 7-8 stats
    cat_arr = np.array(cat_seed_test_losses)
    mlp_arr = np.array(mlp_seed_test_losses)
    diffs = mlp_arr - cat_arr  # positive => CatBoost better

    t_stat, p_val = stats.ttest_rel(mlp_arr, cat_arr)
    # only 1 comparison, Bonferroni factor=1
    p_corr = min(1.0, float(p_val) * 1)
    alpha = 0.05

    mean_diff = float(np.mean(diffs))
    sem_diff = float(stats.sem(diffs)) if len(diffs) > 1 else 0.0
    if len(diffs) > 1:
        ci_low, ci_high = stats.t.interval(0.95, df=len(diffs)-1, loc=mean_diff, scale=sem_diff)
        ci_low, ci_high = float(ci_low), float(ci_high)
    else:
        ci_low, ci_high = mean_diff, mean_diff

    result["summary"] = {
        "catboost_mean_logloss": float(np.mean(cat_arr)),
        "catboost_std_logloss": float(np.std(cat_arr, ddof=1)) if len(cat_arr) > 1 else 0.0,
        "mlp_mean_logloss": float(np.mean(mlp_arr)),
        "mlp_std_logloss": float(np.std(mlp_arr, ddof=1)) if len(mlp_arr) > 1 else 0.0,
        "hypothesis_supported": bool(np.mean(cat_arr) < np.mean(mlp_arr)),
        "n_seeds": len(SEEDS),
    }

    result["statistical_test"] = {
        "test": "paired_t_test",
        "comparison": "MLP logloss vs CatBoost logloss (paired by seed)",
        "t_statistic": float(t_stat),
        "p_value_raw": float(p_val),
        "bonferroni_factor": 1,
        "p_value_corrected": p_corr,
        "alpha": alpha,
        "significant": bool(p_corr < alpha),
        "mean_difference_mlp_minus_catboost": mean_diff,
        "difference_95ci": [ci_low, ci_high],
        "interpretation": "Positive mean difference indicates lower (better) CatBoost logloss.",
    }

    # Step 5 sanity / convergence checks
    cat_better_than_baseline = float(np.mean(cat_train_losses)) < float(baseline_val)
    mlp_better_than_baseline = float(np.mean(mlp_train_losses)) < float(baseline_val)

    result["sanity_checks"] = [
        {
            "name": "catboost_train_vs_trivial_guessing",
            "passes": bool(cat_better_than_baseline),
            "avg_catboost_train_logloss": float(np.mean(cat_train_losses)),
            "baseline_val_logloss": float(baseline_val),
        },
        {
            "name": "mlp_train_vs_trivial_guessing",
            "passes": bool(mlp_better_than_baseline),
            "avg_mlp_train_logloss": float(np.mean(mlp_train_losses)),
            "baseline_val_logloss": float(baseline_val),
        },
        {
            "name": "test_not_better_than_train_overfit_guard",
            "passes": bool((np.mean(cat_arr) >= np.mean(cat_train_losses)) and (np.mean(mlp_arr) >= np.mean(mlp_train_losses))),
            "cat_train_mean": float(np.mean(cat_train_losses)),
            "cat_test_mean": float(np.mean(cat_arr)),
            "mlp_train_mean": float(np.mean(mlp_train_losses)),
            "mlp_test_mean": float(np.mean(mlp_arr)),
        },
    ]

    result["training_convergence"] = {
        "catboost": {
            "max_epochs": CAT_MAX_ITERS,
            "patience": CAT_PATIENCE,
            "best_epochs": cat_best_epochs,
        },
        "mlp": {
            "max_epochs": MLP_MAX_EPOCHS,
            "patience": MLP_PATIENCE,
            "best_epochs": mlp_best_epochs,
        },
    }

    result["runtime_seconds"] = float(time.time() - t0)

    maybe_plot(cat_seed_test_losses, mlp_seed_test_losses, result["warnings"])
    write_json(result)

    print("\nExperiment completed.")
    print(json.dumps(result["summary"], indent=2))
    print(json.dumps(result["statistical_test"], indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        tb = traceback.format_exc()
        fallback = {
            "dataset_used": "unknown (execution failed before dataset finalization)",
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
