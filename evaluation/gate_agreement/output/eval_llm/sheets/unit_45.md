# Eenheid 45

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** Loss-based membership inference attacks against small-data image classifiers and the effect of weight decay and label smoothing

**Hypothese:** Implementing weight decay in small-data image classifiers will significantly reduce the success rate of loss-based membership inference attacks compared to models without weight decay, as measured by the adversary's advantage reduction on CIFAR-10.

**Onderzoeksvraag:** Does implementing weight decay in small-data image classifiers reduce the success rate of loss-based membership inference attacks compared to models without weight decay, as measured by the adversary's advantage reduction on CIFAR-10?

**Uitvoering geslaagd:** True (pogingen: 2)

## Specificatie: stappen

1. 1. Laad CIFAR-10 uit de voorgeïnstalleerde kopie (/datasets/cifar10.npz).
2. 2. Splits de dataset in een trainingsset (80%) en testset (20%). Zorg voor stratificatie per klasse.
3. 3. Implementeer een simpel CNN-model met 2-3 convolutielagen en een afsluitende fully-connected laag.
4. 4. Stel twee trainingsconfiguraties op: één zonder weight decay (standaard L2-regulatie = 0) en één met een specifieke weight decay factor (bv. 0.01).
5. 5. Train beide modellen apart tot convergentie met early stopping op een validatieset dat 10% van de trainingsdata gebruikt, waarbij de beste validatie-epoch per run wordt gerapporteerd.
6. 6. Ontwikkel een loss-based membership inference attacker die voor elk model de membership inference uitvoert, gebruikmakend van de loss-waarden. Bepaal de baseline-advantage zonder weight decay.
7. 7. Evalueer de attacker op de testset en rapporteer de success rate (advantage) voor beide modellen.
8. 8. Herhaal de experimenten voor meerdere initializer-seeds (ten minste 10) om de variantie van de resultaten te meten.
9. 9. Voer een gepaarde t-test uit tussen de success rates van de aanvaller op de modellen met en zonder weight decay om statistische significantie te toetsen, met een alpha van 0.05.
10. 10. Controleer na het experiment of de standaard L2-regulated model duidelijk beter dan kans scoort op de classificatietaak om ervoor te zorgen dat het model zinvol is en convergentie is bereikt.

**Verwachte output:** Rapportage van de success rate (advantage) van de membership inference attack voor modellen met en zonder weight decay, inclusief gemiddelde, standaardafwijking, en significantieniveau van de waargenomen verschillen.

**Dataset (motivatie):** The hypothesis pertains to vulnerabilities in classifiers specifically on CIFAR-10 data. Only real-world data captures the nuances that might affect attack success rates, making it essential to use the existing CIFAR-10 dataset.

## Convergentie (berekend uit output.json)

| Conditie | Max. epochs | Runs | Beste epoch in de laatste epochs | Vanaf epoch |
| --- | --- | --- | --- | --- |
| no_weight_decay | 60 | 10 | 0 | 54 |
| with_weight_decay | 60 | 10 | 0 | 54 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)", "deviations": [], "warnings": [], "experiment": {"seeds": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "split": {"global_train_test": "80/20 stratified over samengevoegde CIFAR-10 (60k)", "validation": "10% stratified van de 80%-trainpool", "global_split_random_state": 42, "validation_split_random_state": 123}, "model": "SmallCNN(3 conv + BN + ReLU + pooling + fc)", "optimizer": "SGD(momentum=0.9, nesterov=True)", "lr_schedule": "cosine decay per epoch", "lr_max": 0.1, "batch_size_train": 512, "batch_size_eval": 1024, "max_epochs": 60, "patience": 7, "min_delta": 0.02, "label_smoothing": 0.0, "weight_decay_conditions": {"no_weight_decay": 0.0, "with_weight_decay": 0.0001}, "attack": {"type": "loss-threshold membership inference", "threshold_calibration": "max advantage on member-train-losses vs validation-losses", "evaluation": "member-train-losses vs holdout-test-losses", "threshold_grid_quantiles": 500}}, "dataset_inspection": {"X_all_shape": [60000, 32, 32, 3], "y_all_shape": [60000], "dtype_X": "uint8", "dtype_y": "int64", "num_classes": 10, "classes": ["airplane", "automobile", "bird", "cat", "deer", "... (5 van 10 items weggelaten)"], "class_counts": {"0": 6000, "1": 6000, "2": 6000, "3": 6000, "4": 6000, "5": 6000, "6": 6000, "7": 6000, "8": 6000, "9": 6000}, "split_sizes": {"train_for_fitting": 43200, "validation": 4800, "holdout_test": 12000}}, "results": {"per_seed": [{"seed": 0, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 14, "stopped_epoch": 21, "best_val_loss": 1.0048, "train_acc_member_set": 0.6754, "validation_acc": 0.64, "test_acc": 0.652, "member_loss_mean": 0.9126, "validation_loss_mean": 1.0048, "test_loss_mean": 0.9885, "attack_calibration": {"threshold": 1.0201, "calibration_advantage": 0.0244, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0246, "success_rate": 0.5123, "tpr": 0.6824, "fpr": 0.6577}, "train_loss_start": 1.7149, "train_loss_end": 0.7145}, "with_weight_decay": {"weight_decay": 0.0001, "best_epoch": 3, "stopped_epoch": 10, "best_val_loss": 1.3595, "train_acc_member_set": 0.5117, "validation_acc": 0.5102, "test_acc": 0.5063, "member_loss_mean": 1.3284, "validation_loss_mean": 1.3595, "test_loss_mean": 1.3441, "attack_calibration": {"threshold": 1.9146, "calibration_advantage": 0.0137, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0092, "success_rate": 0.5046, "tpr": 0.7574, "fpr": 0.7482}, "train_loss_start": 1.7022, "train_loss_end": 0.8846}}, {"seed": 1, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 19, "stopped_epoch": 26, "best_val_loss": 0.8845, "train_acc_member_set": 0.7302, "validation_acc": 0.6929, "test_acc": 0.6945, "member_loss_mean": 0.7709, "validation_loss_mean": 0.8845, "test_loss_mean": 0.8719, "attack_calibration": {"threshold": 1.0857, "calibration_advantage": 0.0363, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0381, "success_rate": 0.519, "tpr": 0.7531, "fpr": 0.715}, "train_loss_start": 1.7117, "train_loss_end": 0.6726}, "with_weight_decay": {"weight_decay": 0.0001, "best_epoch": 34, "stopped_epoch": 41, "best_val_loss": 0.8256, "train_acc_member_set": 0.7628, "validation_acc": 0.7117, "test_acc": 0.7173, "member_loss_mean": 0.675, "validation_loss_mean": 0.8256, "test_loss_mean": 0.8116, "attack_calibration": {"threshold": 0.8495, "calibration_advantage": 0.055, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0448, "success_rate": 0.5224, "tpr": 0.7274, "fpr": 0.6827}, "train_loss_start": 1.7169, "train_loss_end": 0.6017}}, {"seed": 2, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 13, "stopped_epoch": 20, "best_val_loss": 1.0313, "train_acc_member_set": 0.653, "validation_acc": 0.6335, "test_acc": 0.6258, "member_loss_mean": 0.9659, "validation_loss_mean": 1.0313, "test_loss_mean": 1.0418, "attack_calibration": {"threshold": 0.4568, "calibration_advantage": 0.0269, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0173, "success_rate": 0.5087, "tpr": 0.447, "fpr": 0.4297}, "train_loss_start": 1.7006, "train_loss_end": 0.7249}, "with_weight_decay": {"weight_decay": 0.0001, "best_epoch": 6, "stopped_epoch": 13, "best_val_loss": 1.1853, "train_acc_member_set": 0.6024, "validation_acc": 0.5971, "test_acc": 0.5897, "member_loss_mean": 1.1383, "validation_loss_mean": 1.1853, "test_loss_mean": 1.1709, "attack_calibration": {"threshold": 2.2929, "calibration_advantage": 0.025, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0072, "success_rate": 0.5036, "tpr": 0.8593, "fpr": 0.8521}, "train_loss_start": 1.6999, "train_loss_end": 0.8331}}, {"seed": 3, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 5, "stopped_epoch": 12, "best_val_loss": 1.1246, "train_acc_member_set": 0.6066, "validation_acc": 0.6002, "test_acc": 0.5996, "member_loss_mean": 1.0854, "validation_loss_mean": 1.1246, "test_loss_mean": 1.1063, "attack_calibration": {"threshold": 1.7316, "calibration_advantage": 0.0156, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0095, "success_rate": 0.5047, "tpr": 0.787, "fpr": 0.7775}, "train_loss_start": 1.7366, "train_loss_end": 0.8247}, "with_weight_decay": {"weight_decay": 0.0001, "best_epoch": 15, "stopped_epoch": 22, "best_val_loss": 1.0606, "train_acc_member_set": 0.6474, "validation_acc": 0.6238, "test_acc": 0.6241, "member_loss_mean": 0.9819, "validation_loss_mean": 1.0606, "test_loss_mean": 1.0666, "attack_calibration": {"threshold": 1.0703, "calibration_advantage": 0.03, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0268, "success_rate": 0.5134, "tpr": 0.6758, "fpr": 0.649}, "train_loss_start": 1.7362, "train_loss_end": 0.7043}}, {"seed": 4, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 10, "stopped_epoch": 17, "best_val_loss": 1.0203, "train_acc_member_set": 0.6491, "validation_acc": 0.6323, "test_acc": 0.6291, "member_loss_mean": 0.9633, "validation_loss_mean": 1.0203, "test_loss_mean": 1.0156, "attack_calibration": {"threshold": 0.9142, "calibration_advantage": 0.0225, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0185, "success_rate": 0.5093, "tpr": 0.6134, "fpr": 0.5949}, "train_loss_start": 1.7137, "train_loss_end": 0.7876}, "with_weight_decay": {"weight_decay": 0.0001, "best_epoch": 20, "stopped_epoch": 27, "best_val_loss": 0.9871, "train_acc_member_set": 0.6812, "validation_acc": 0.6523, "test_acc": 0.6522, "member_loss_mean": 0.891, "validation_loss_mean": 0.9871, "test_loss_mean": 0.9767, "attack_calibration": {"threshold": 1.5959, "calibration_advantage": 0.0325, "calibration_member_n": 4800, "calibration_nonmember_n": 4800}, "attack_evaluation": {"advantage": 0.0287, "success_rate": 0.5144, "tpr": 0.8017, "fpr": 0.773}, "train_loss_start": 1.704, "train_loss_end": 0.6944}}, "... (5 van 10 items weggelaten)"], "attack_advantage": {"no_weight_decay": {"mean": 0.0232, "std": 0.0102, "n": 10}, "with_weight_decay": {"mean": 0.0244, "std": 0.0111, "n": 10}, "per_seed_no_weight_decay": [0.0246, 0.0381, 0.0173, 0.0095, 0.0185, "... (5 van 10 items weggelaten; mean=0.0232, min=0.0095, max=0.0381)"], "per_seed_with_weight_decay": [0.0092, 0.0448, 0.0072, 0.0268, 0.0287, "... (5 van 10 items weggelaten; mean=0.0244, min=0.0072, max=0.0448)"], "mean_difference_no_minus_wd": -0.0012, "baseline_advantage_no_weight_decay_mean": 0.0232}, "attack_success_rate": {"no_weight_decay": {"mean": 0.5116, "std": 0.0051, "n": 10}, "with_weight_decay": {"mean": 0.5122, "std": 0.0055, "n": 10}, "per_seed_no_weight_decay": [0.5123, 0.519, 0.5087, 0.5047, 0.5093, "... (5 van 10 items weggelaten; mean=0.5116, min=0.5047, max=0.519)"], "per_seed_with_weight_decay": [0.5046, 0.5224, 0.5036, 0.5134, 0.5144, "... (5 van 10 items weggelaten; mean=0.5122, min=0.5036, max=0.5224)"], "mean_difference_no_minus_wd": -0.0006}, "classification_accuracy": {"test_accuracy_no_weight_decay": {"mean": 0.6515, "std": 0.0366, "n": 10}, "test_accuracy_with_weight_decay": {"mean": 0.6292, "std": 0.0585, "n": 10}, "train_accuracy_no_weight_decay": {"mean": 0.6766, "std": 0.0464, "n": 10}, "train_accuracy_with_weight_decay": {"mean": 0.6545, "std": 0.0701, "n": 10}}, "paired_t_test": {"primary_metric": "attack_success_rate", "alpha": 0.05, "success_rate_test": {"t_statistic": -0.3122, "p_value": 0.762, "significant": false}, "advantage_test": {"t_statistic": -0.3122, "p_value": 0.762, "significant": false}}, "hypothesis_check": {"research_question": "Does weight decay reduce loss-based MIA success compared to no weight decay?", "mean_advantage_reduction_no_minus_wd": -0.0012, "direction_supports_hypothesis": false, "significant_on_success_rate_alpha_0_05": false}}, "training_convergence": {"no_weight_decay": {"max_epochs": 60, "patience": 7, "best_epochs": [14, 19, 13, 5, 10, "... (5 van 10 items weggelaten; mean=14.0, min=5, max=23)"], "last_window_start_epoch": 54, "fraction_best_in_last_window": 0.0}, "with_weight_decay": {"max_epochs": 60, "patience": 7, "best_epochs": [3, 34, 6, 15, 20, "... (5 van 10 items weggelaten; mean=15.5, min=3, max=34)"], "last_window_start_epoch": 54, "fraction_best_in_last_window": 0.0}}, "sanity_checks": [{"name": "no_weight_decay_test_accuracy_above_chance", "passes": true, "mean_test_accuracy": 0.6515, "chance_level": 0.1}, {"name": "with_weight_decay_test_accuracy_above_chance", "passes": true, "mean_test_accuracy": 0.6292, "chance_level": 0.1}, {"name": "train_loss_decreased_all_runs", "passes": true, "num_checked": 20, "num_pass": 20}, {"name": "baseline_attack_advantage_positive_no_weight_decay", "passes": true, "mean_advantage_no_weight_decay": 0.0232}, {"name": "train_acc_higher_than_test_acc_no_weight_decay", "passes": true, "mean_train_minus_test_gap": 0.0251}]}
```

## Stdout (laatste 3000 tekens)

```
.1986 val_loss=1.4698 val_acc=0.4810 ep_sec=16.5 total_sec=48.7
[seed=9] wd=0.0001 ep=004 lr=0.09938 train_loss=1.1187 val_loss=2.7324 val_acc=0.3792 ep_sec=16.3 total_sec=65.0
[seed=9] wd=0.0001 ep=005 lr=0.09891 train_loss=1.0670 val_loss=1.8177 val_acc=0.3835 ep_sec=16.1 total_sec=81.1
[seed=9] wd=0.0001 ep=006 lr=0.09830 train_loss=1.0184 val_loss=1.1226 val_acc=0.6006 ep_sec=16.0 total_sec=97.1
[seed=9] wd=0.0001 ep=007 lr=0.09755 train_loss=0.9769 val_loss=1.2655 val_acc=0.5575 ep_sec=16.1 total_sec=113.2
[seed=9] wd=0.0001 ep=008 lr=0.09668 train_loss=0.9479 val_loss=1.2666 val_acc=0.5523 ep_sec=16.3 total_sec=129.5
[seed=9] wd=0.0001 ep=009 lr=0.09568 train_loss=0.9176 val_loss=1.1748 val_acc=0.5858 ep_sec=15.9 total_sec=145.4
[seed=9] wd=0.0001 ep=010 lr=0.09455 train_loss=0.8912 val_loss=1.5846 val_acc=0.4952 ep_sec=15.8 total_sec=161.2
[seed=9] wd=0.0001 ep=011 lr=0.09330 train_loss=0.8752 val_loss=1.2601 val_acc=0.5615 ep_sec=16.1 total_sec=177.3
[seed=9] wd=0.0001 ep=012 lr=0.09193 train_loss=0.8565 val_loss=1.7543 val_acc=0.4729 ep_sec=16.0 total_sec=193.4
[seed=9] wd=0.0001 ep=013 lr=0.09045 train_loss=0.8375 val_loss=1.0546 val_acc=0.6329 ep_sec=16.2 total_sec=209.6
[seed=9] wd=0.0001 ep=014 lr=0.08886 train_loss=0.8220 val_loss=1.3172 val_acc=0.5681 ep_sec=16.3 total_sec=225.9
[seed=9] wd=0.0001 ep=015 lr=0.08716 train_loss=0.8071 val_loss=1.8539 val_acc=0.4702 ep_sec=16.3 total_sec=242.2
[seed=9] wd=0.0001 ep=016 lr=0.08536 train_loss=0.7984 val_loss=1.0499 val_acc=0.6425 ep_sec=16.1 total_sec=258.3
[seed=9] wd=0.0001 ep=017 lr=0.08346 train_loss=0.7873 val_loss=1.5757 val_acc=0.4971 ep_sec=15.9 total_sec=274.2
[seed=9] wd=0.0001 ep=018 lr=0.08147 train_loss=0.7767 val_loss=1.0802 val_acc=0.6231 ep_sec=15.9 total_sec=290.1
[seed=9] wd=0.0001 ep=019 lr=0.07939 train_loss=0.7672 val_loss=0.9556 val_acc=0.6737 ep_sec=16.0 total_sec=306.0
[seed=9] wd=0.0001 ep=020 lr=0.07723 train_loss=0.7520 val_loss=0.9723 val_acc=0.6579 ep_sec=16.0 total_sec=322.1
[seed=9] wd=0.0001 ep=021 lr=0.07500 train_loss=0.7465 val_loss=1.1817 val_acc=0.6167 ep_sec=16.1 total_sec=338.2
[seed=9] wd=0.0001 ep=022 lr=0.07270 train_loss=0.7371 val_loss=0.9514 val_acc=0.6644 ep_sec=16.3 total_sec=354.5
[seed=9] wd=0.0001 ep=023 lr=0.07034 train_loss=0.7313 val_loss=0.9603 val_acc=0.6648 ep_sec=16.2 total_sec=370.7
[seed=9] wd=0.0001 ep=024 lr=0.06792 train_loss=0.7206 val_loss=0.9967 val_acc=0.6608 ep_sec=16.0 total_sec=386.7
[seed=9] wd=0.0001 ep=025 lr=0.06545 train_loss=0.7114 val_loss=1.3017 val_acc=0.5740 ep_sec=16.1 total_sec=402.8
[seed=9] wd=0.0001 ep=026 lr=0.06294 train_loss=0.7054 val_loss=1.0135 val_acc=0.6460 ep_sec=16.0 total_sec=418.7
[seed=9] wd=0.0001 early-stop at epoch 26
[INFO] seed=9 with_weight_decay: test_acc=0.6669, attack_adv=0.0248, success_rate=0.5124, best_epoch=19
[INFO] SEED 9 complete and checkpointed
Plot generation failed: TypeError("boxplot() got an unexpected keyword argument 'labels'")
[INFO] Experiment finished successfully

```

## Code

```python
import os, json, time, traceback
import numpy as np
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader, Subset
from sklearn.model_selection import train_test_split
from scipy.stats import ttest_rel
import matplotlib.pyplot as plt

torch.set_num_threads(2)

OUTPUT_JSON = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def safe_float(x):
    try:
        return float(x)
    except Exception:
        return None


def summarize(arr_like):
    arr = np.array(arr_like, dtype=np.float64)
    if len(arr) == 0:
        return {"mean": None, "std": None, "n": 0}
    if len(arr) == 1:
        return {"mean": float(arr[0]), "std": 0.0, "n": 1}
    return {"mean": float(arr.mean()), "std": float(arr.std(ddof=1)), "n": int(len(arr))}


def safe_write(output_obj):
    output_obj.setdefault("dataset_used", "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)")
    output_obj.setdefault("deviations", [])
    output_obj.setdefault("warnings", [])
    with open(OUTPUT_JSON, "w") as f:
        json.dump(output_obj, f, indent=2)


class SmallCNN(nn.Module):
    # 3 conv-lagen + fc (voldoet aan 2-3 conv-lagen eis)
    def __init__(self, num_classes=10):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 12, kernel_size=3, padding=1),
            nn.BatchNorm2d(12),
            nn.ReLU(),
            nn.MaxPool2d(2),

            nn.Conv2d(12, 24, kernel_size=3, padding=1),
            nn.BatchNorm2d(24),
            nn.ReLU(),
            nn.MaxPool2d(2),

            nn.Conv2d(24, 48, kernel_size=3, padding=1),
            nn.BatchNorm2d(48),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((1, 1)),
        )
        self.fc = nn.Linear(48, num_classes)

    def forward(self, x):
        x = self.features(x)
        x = x.flatten(1)
        return self.fc(x)


def evaluate_losses_and_acc(model, loader):
    model.eval()
    losses = []
    correct = 0
    total = 0
    with torch.no_grad():
        for xb, yb in loader:
            logits = model(xb)
            logp = torch.log_softmax(logits, dim=1)
            batch_losses = -logp[torch.arange(len(yb)), yb]
            losses.append(batch_losses.cpu().numpy())
            pred = logits.argmax(dim=1)
            correct += (pred == yb).sum().item()
            total += len(yb)
    return np.concatenate(losses).astype(np.float64), (correct / total)


def fit_loss_threshold(member_losses, nonmember_cal_losses, seed, num_thresholds=500):
    """
    Calibratie van threshold met member-losses vs nonmember (validatie)-losses.
    """
    rng = np.random.default_rng(seed)
    m_perm = rng.permutation(len(member_losses))
    m_cal = member_losses[m_perm[:len(nonmember_cal_losses)]]

    joined = np.concatenate([m_cal, nonmember_cal_losses])
    thresholds = np.quantile(joined, np.linspace(0.0, 1.0, num_thresholds))

    best_adv = -1e9
    best_thr = float(thresholds[0])
    for thr in thresholds:
        tpr = (m_cal <= thr).mean()
        fpr = (nonmember_cal_losses <= thr).mean()
        adv = tpr - fpr
        if adv > best_adv:
            best_adv = adv
            best_thr = float(thr)

    return {
        "threshold": best_thr,
        "calibration_advantage": float(best_adv),
        "calibration_member_n": int(len(m_cal)),
        "calibration_nonmember_n": int(len(nonmember_cal_losses)),
    }


def evaluate_attack_with_threshold(member_losses, nonmember_test_losses, threshold):
    tpr = (member_losses <= threshold).mean()
    fpr = (nonmember_test_losses <= threshold).mean()
    advantage = tpr - fpr
    success_rate = 0.5 * (1.0 + advantage)
    return {
        "advantage": float(advantage),
        "success_rate": float(success_rate),
        "tpr": float(tpr),
        "fpr": float(fpr),
    }


def train_one_model(train_ds, val_loader, seed, weight_decay, cfg):
    torch.manual_seed(seed)
    np.random.seed(seed)

    model = SmallCNN(num_classes=10)
    criterion = nn.CrossEntropyLoss(label_smoothing=cfg["label_smoothing"])
    optimizer = torch.optim.SGD(
        model.parameters(),
        lr=cfg["lr_max"],
        momentum=cfg["momentum"],
        nesterov=True,
        weight_decay=weight_decay,
    )

    # Seeded dataloader-shuffle voor reproduceerbaarheid per initializer-seed
    g = torch.Generator()
    g.manual_seed(seed)
    train_loader = DataLoader(train_ds, batch_size=cfg["batch_size_train"], shuffle=True, generator=g)

    best_val_loss = float("inf")
    best_epoch = 0
    best_state = None
    bad_epochs = 0
    history = []

    max_epochs = cfg["max_epochs"]
    patience = cfg["patience"]
    min_delta = cfg["min_delta"]

    t0_all = time.time()
    print(f"[seed={seed}] train start wd={weight_decay}")

    for epoch in range(1, max_epochs + 1):
        # cosine lr
        lr = cfg["lr_max"] * 0.5 * (1.0 + np.cos(np.pi * (epoch - 1) / max_epochs))
        for pg in optimizer.param_groups:
            pg["lr"] = float(lr)

        t0_ep = time.time()
        model.train()
        tr_loss_sum = 0.0
        tr_n = 0

        for xb, yb in train_loader:
            optimizer.zero_grad()
            logits = model(xb)
            loss = criterion(logits, yb)
            loss.backward()
            optimizer.step()
            tr_loss_sum += loss.item() * len(yb)
            tr_n += len(yb)

        train_loss = tr_loss_sum / max(tr_n, 1)

        # validatie
        model.eval()
        val_loss_sum = 0.0
        val_n = 0
        val_correct = 0
        with torch.no_grad():
            for xb, yb in val_loader:
                logits = model(xb)
                vloss = criterion(logits, yb)
                val_loss_sum += vloss.item() * len(yb)
                val_n += len(yb)
                val_correct += (logits.argmax(dim=1) == yb).sum().item()

        val_loss = val_loss_sum / max(val_n, 1)
        val_acc = val_correct / max(val_n, 1)

        history.append({
            "epoch": int(epoch),
            "lr": float(lr),
            "train_loss": float(train_loss),
            "val_loss": float(val_loss),
            "val_acc": float(val_acc),
        })

        ep_sec = time.time() - t0_ep
        total_sec = time.time() - t0_all
        print(
            f"[seed={seed}] wd={weight_decay} ep={epoch:03d} "
            f"lr={lr:.5f} train_loss={train_loss:.4f} val_loss={val_loss:.4f} "
            f"val_acc={val_acc:.4f} ep_sec={ep_sec:.1f} total_sec={total_sec:.1f}"
        )

        if val_loss < (best_val_loss - min_delta):
            best_val_loss = val_loss
            best_epoch = epoch
            bad_epochs = 0
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
        else:
            bad_epochs += 1
            if bad_epochs >= patience:
                print(f"[seed={seed}] wd={weight_decay} early-stop at epoch {epoch}")
                break

    stopped_epoch = epoch

    if best_state is not None:
        model.load_state_dict(best_state)

    return {
        "model": model,
        "history": history,
        "best_epoch": int(best_epoch),
        "stopped_epoch": int(stopped_epoch),
        "best_val_loss": float(best_val_loss),
    }


output = {
    "dataset_used": "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "seeds": list(range(10)),
        "split": {
            "global_train_test": "80/20 stratified over samengevoegde CIFAR-10 (60k)",
            "validation": "10% stratified van de 80%-trainpool",
            "global_split_random_state": 42,
            "validation_split_random_state": 123,
        },
        "model": "SmallCNN(3 conv + BN + ReLU + pooling + fc)",
        "optimizer": "SGD(momentum=0.9, nesterov=True)",
        "lr_schedule": "cosine decay per epoch",
        "lr_max": 0.1,
        "batch_size_train": 512,
        "batch_size_eval": 1024,
        "max_epochs": 60,
        "patience": 7,
        "min_delta": 0.02,
        "label_smoothing": 0.0,
        "weight_decay_conditions": {
            "no_weight_decay": 0.0,
            "with_weight_decay": 1e-4,
        },
        "attack": {
            "type": "loss-threshold membership inference",
            "threshold_calibration": "max advantage on member-train-losses vs validation-losses",
            "evaluation": "member-train-losses vs holdout-test-losses",
            "threshold_grid_quantiles": 500,
        },
    },
    "dataset_inspection": {},
    "results": {
        "per_seed": []
    },
    "training_convergence": {
        "no_weight_decay": {"max_epochs": 60, "patience": 7, "best_epochs": []},
        "with_weight_decay": {"max_epochs": 60, "patience": 7, "best_epochs": []},
    },
    "sanity_checks": []
}

safe_write(output)

try:
    print("[INFO] Load CIFAR-10 from /datasets/cifar10.npz")
    data = np.load("/datasets/cifar10.npz", allow_pickle=True)
    x_train = data["x_train"]
    y_train = data["y_train"]
    x_test = data["x_test"]
    y_test = data["y_test"]
    classes = [str(c) for c in data["classes"]]

    X_all = np.concatenate([x_train, x_test], axis=0)
    y_all = np.concatenate([y_train, y_test], axis=0)

    uniq, cnt = np.unique(y_all, return_counts=True)
    class_count = {str(int(k)): int(v) for k, v in zip(uniq, cnt)}

    output["dataset_inspection"] = {
        "X_all_shape": list(X_all.shape),
        "y_all_shape": list(y_all.shape),
        "dtype_X": str(X_all.dtype),
        "dtype_y": str(y_all.dtype),
        "num_classes": int(len(np.unique(y_all))),
        "classes": classes,
        "class_counts": class_count,
    }
    safe_write(output)

    print("[INFO] Build stratified 80/20 split, then 10% validation from train-pool")
    idx_all = np.arange(len(y_all))
    train_pool_idx, holdout_test_idx = train_test_split(
        idx_all,
        test_size=0.2,
        stratify=y_all,
        random_state=42,
    )

    train_idx, val_idx = train_test_split(
        train_pool_idx,
        test_size=0.1,
        stratify=y_all[train_pool_idx],
        random_state=123,
    )

    output["dataset_inspection"]["split_sizes"] = {
        "train_for_fitting": int(len(train_idx)),
        "validation": int(len(val_idx)),
        "holdout_test": int(len(holdout_test_idx)),
    }
    safe_write(output)

    # Decode/convert exact één keer naar tensors
    print("[INFO] Convert images to float tensors once (cache in-memory)")
    X_tensor = torch.tensor(X_all, dtype=torch.float32).permute(0, 3, 1, 2) / 255.0
    y_tensor = torch.tensor(y_all, dtype=torch.long)

    base_ds = TensorDataset(X_tensor, y_tensor)
    train_ds = Subset(base_ds, train_idx.tolist())
    val_ds = Subset(base_ds, val_idx.tolist())
    test_ds = Subset(base_ds, holdout_test_idx.tolist())

    val_loader_eval = DataLoader(val_ds, batch_size=output["experiment"]["batch_size_eval"], shuffle=False)
    test_loader_eval = DataLoader(test_ds, batch_size=output["experiment"]["batch_size_eval"], shuffle=False)

    cfg = {
        "lr_max": output["experiment"]["lr_max"],
        "momentum": 0.9,
        "batch_size_train": output["experiment"]["batch_size_train"],
        "max_epochs": output["experiment"]["max_epochs"],
        "patience": output["experiment"]["patience"],
        "min_delta": output["experiment"]["min_delta"],
        "label_smoothing": output["experiment"]["label_smoothing"],
    }

    seeds = output["experiment"]["seeds"]
    conds = [("no_weight_decay", 0.0), ("with_weight_decay", 1e-4)]

    for seed in seeds:
        print("=" * 90)
        print(f"[INFO] START SEED {seed}")
        seed_record = {"seed": int(seed)}

        for cond_name, wd in conds:
            print(f"[INFO] seed={seed} condition={cond_name} wd={wd}")
            res = train_one_model(train_ds, val_loader_eval, seed, wd, cfg)
            model = res["model"]

            train_loader_eval = DataLoader(train_ds, batch_size=output["experiment"]["batch_size_eval"], shuffle=False)
            member_losses, member_acc = evaluate_losses_and_acc(model, train_loader_eval)
            val_losses, val_acc = evaluate_losses_and_acc(model, val_loader_eval)
            test_losses, test_acc = evaluate_losses_and_acc(model, test_loader_eval)

            attack_cal = fit_loss_threshold(member_losses, val_losses, seed=seed + 1000)
            attack_eval = evaluate_attack_with_threshold(member_losses, test_losses, attack_cal["threshold"])

            start_train_loss = res["history"][0]["train_loss"] if len(res["history"]) > 0 else None
            end_train_loss = res["history"][-1]["train_loss"] if len(res["history"]) > 0 else None

            cond_rec = {
                "weight_decay": float(wd),
                "best_epoch": int(res["best_epoch"]),
                "stopped_epoch": int(res["stopped_epoch"]),
                "best_val_loss": float(res["best_val_loss"]),
                "train_acc_member_set": float(member_acc),
                "validation_acc": float(val_acc),
                "test_acc": float(test_acc),
                "member_loss_mean": float(np.mean(member_losses)),
                "validation_loss_mean": float(np.mean(val_losses)),
                "test_loss_mean": float(np.mean(test_losses)),
                "attack_calibration": attack_cal,
                "attack_evaluation": attack_eval,
                "train_loss_start": safe_float(start_train_loss),
                "train_loss_end": safe_float(end_train_loss),
            }

            seed_record[cond_name] = cond_rec
            output["training_convergence"][cond_name]["best_epochs"].append(int(res["best_epoch"]))

            print(
                f"[INFO] seed={seed} {cond_name}: "
                f"test_acc={test_acc:.4f}, attack_adv={attack_eval['advantage']:.4f}, "
                f"success_rate={attack_eval['success_rate']:.4f}, best_epoch={res['best_epoch']}"
            )

            # Tussentijds checkpoint na elke conditie
            tmp = output["results"].get("per_seed", [])
            if len(tmp) > 0 and tmp[-1].get("seed") == seed:
                tmp[-1] = seed_record
            else:
                tmp.append(seed_record)
            output["results"]["per_seed"] = tmp
            safe_write(output)

        # Zorg dat seed_record definitief staat
        tmp = output["results"].get("per_seed", [])
        if len(tmp) > 0 and tmp[-1].get("seed") == seed:
            tmp[-1] = seed_record
        else:
            tmp.append(seed_record)
        output["results"]["per_seed"] = tmp
        safe_write(output)
        print(f"[INFO] SEED {seed} complete and checkpointed")

    # Aggregatie
    per_seed = output["results"]["per_seed"]
    adv_no = [r["no_weight_decay"]["attack_evaluation"]["advantage"] for r in per_seed]
    adv_wd = [r["with_weight_decay"]["attack_evaluation"]["advantage"] for r in per_seed]
    sr_no = [r["no_weight_decay"]["attack_evaluation"]["success_rate"] for r in per_seed]
    sr_wd = [r["with_weight_decay"]["attack_evaluation"]["success_rate"] for r in per_seed]
    te_no = [r["no_weight_decay"]["test_acc"] for r in per_seed]
    te_wd = [r["with_weight_decay"]["test_acc"] for r in per_seed]
    tr_no = [r["no_weight_decay"]["train_acc_member_set"] for r in per_seed]
    tr_wd = [r["with_weight_decay"]["train_acc_member_set"] for r in per_seed]

    # stap 9: gepaarde t-test tussen success rates
    t_stat_sr, p_val_sr = ttest_rel(sr_no, sr_wd)
    # extra: ook op advantage (informatief)
    t_stat_adv, p_val_adv = ttest_rel(adv_no, adv_wd)

    output["results"]["attack_advantage"] = {
        "no_weight_decay": summarize(adv_no),
        "with_weight_decay": summarize(adv_wd),
        "per_seed_no_weight_decay": [float(x) for x in adv_no],
        "per_seed_with_weight_decay": [float(x) for x in adv_wd],
        "mean_difference_no_minus_wd": float(np.mean(np.array(adv_no) - np.array(adv_wd))),
        "baseline_advantage_no_weight_decay_mean": float(np.mean(adv_no)),
    }
    output["results"]["attack_success_rate"] = {
        "no_weight_decay": summarize(sr_no),
        "with_weight_decay": summarize(sr_wd),
        "per_seed_no_weight_decay": [float(x) for x in sr_no],
        "per_seed_with_weight_decay": [float(x) for x in sr_wd],
        "mean_difference_no_minus_wd": float(np.mean(np.array(sr_no) - np.array(sr_wd))),
    }
    output["results"]["classification_accuracy"] = {
        "test_accuracy_no_weight_decay": summarize(te_no),
        "test_accuracy_with_weight_decay": summarize(te_wd),
        "train_accuracy_no_weight_decay": summarize(tr_no),
        "train_accuracy_with_weight_decay": summarize(tr_wd),
    }
    output["results"]["paired_t_test"] = {
        "primary_metric": "attack_success_rate",
        "alpha": 0.05,
        "success_rate_test": {
            "t_statistic": float(t_stat_sr),
            "p_value": float(p_val_sr),
            "significant": bool(p_val_sr < 0.05),
        },
        "advantage_test": {
            "t_statistic": float(t_stat_adv),
            "p_value": float(p_val_adv),
            "significant": bool(p_val_adv < 0.05),
        }
    }

    reduction_adv = float(np.mean(np.array(adv_no) - np.array(adv_wd)))
    output["results"]["hypothesis_check"] = {
        "research_question": "Does weight decay reduce loss-based MIA success compared to no weight decay?",
        "mean_advantage_reduction_no_minus_wd": reduction_adv,
        "direction_supports_hypothesis": bool(reduction_adv > 0),
        "significant_on_success_rate_alpha_0_05": bool(p_val_sr < 0.05),
    }

    # Sanity checks (elk met passes)
    loss_decrease_flags = []
    for r in per_seed:
        for c in ["no_weight_decay", "with_weight_decay"]:
            ls = r[c]["train_loss_start"]
            le = r[c]["train_loss_end"]
            if ls is not None and le is not None:
                loss_decrease_flags.append(le < ls)

    output["sanity_checks"] = [
        {
            "name": "no_weight_decay_test_accuracy_above_chance",
            "passes": bool(np.mean(te_no) > 0.10),
            "mean_test_accuracy": float(np.mean(te_no)),
            "chance_level": 0.10,
        },
        {
            "name": "with_weight_decay_test_accuracy_above_chance",
            "passes": bool(np.mean(te_wd) > 0.10),
            "mean_test_accuracy": float(np.mean(te_wd)),
            "chance_level": 0.10,
        },
        {
            "name": "train_loss_decreased_all_runs",
            "passes": bool(all(loss_decrease_flags)) if len(loss_decrease_flags) > 0 else False,
            "num_checked": int(len(loss_decrease_flags)),
            "num_pass": int(sum(loss_decrease_flags)) if len(loss_decrease_flags) > 0 else 0,
        },
        {
            "name": "baseline_attack_advantage_positive_no_weight_decay",
            "passes": bool(np.mean(adv_no) > 0.0),
            "mean_advantage_no_weight_decay": float(np.mean(adv_no)),
        },
        {
            "name": "train_acc_higher_than_test_acc_no_weight_decay",
            "passes": bool(np.mean(np.array(tr_no) - np.array(te_no)) >= 0.0),
            "mean_train_minus_test_gap": float(np.mean(np.array(tr_no) - np.array(te_no))),
        },
    ]

    # Convergentie-check volgens frameworkregel
    for cond in ["no_weight_decay", "with_weight_decay"]:
        info = output["training_convergence"][cond]
        max_epochs = int(info["max_epochs"])
        patience = int(info["patience"])
        last_window = max(patience, int(np.ceil(0.1 * max_epochs)), 2)
        window_start = max_epochs - last_window + 1
        best_epochs = info["best_epochs"]

        if len(best_epochs) > 0:
            frac_tail = float(np.mean([ep >= window_start for ep in best_epochs]))
            info["last_window_start_epoch"] = int(window_start)
            info["fraction_best_in_last_window"] = frac_tail
            if frac_tail > 0.30:
                output["warnings"].append(
                    f"Convergence warning: {cond} has {frac_tail:.2%} best epochs in final window (>30%)."
                )

    # Stap 10 expliciet: L2-model duidelijk boven kans
    if np.mean(te_wd) <= 0.10:
        output["warnings"].append("Stap-10 waarschuwing: L2-regulated model niet boven kansniveau; interpretatie beperkt.")

    # Plot
    try:
        plt.figure(figsize=(8, 5))
        x1, x2 = 1, 2
        plt.boxplot([adv_no, adv_wd], positions=[x1, x2], widths=0.45, labels=["No WD", "With WD"])
        for i in range(len(adv_no)):
            plt.plot([x1, x2], [adv_no[i], adv_wd[i]], marker="o", alpha=0.45, linewidth=1)
        plt.axhline(0.0, color="gray", linestyle="--", linewidth=1)
        plt.ylabel("Membership inference advantage (TPR - FPR)")
        plt.title("Loss-based MIA advantage on CIFAR-10\n(no weight decay vs weight decay)")
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=150)
        plt.close()
        print(f"[INFO] Saved plot to {PLOT_PATH}")
    except Exception as pe:
        msg = f"Plot generation failed: {repr(pe)}"
        print(msg)
        output["warnings"].append(msg)

    safe_write(output)
    print("[INFO] Experiment finished successfully")

except Exception as e:
    err = traceback.format_exc()
    print("[FATAL ERROR]", repr(e))
    print(err)
    output["warnings"].append(f"Execution failed: {repr(e)}")
    output["warnings"].append(err)
    safe_write(output)

```
