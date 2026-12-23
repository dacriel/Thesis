# Eenheid 01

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
| no_weight_decay | 100 | 10 | 0 | 91 |
| with_weight_decay | 100 | 10 | 0 | 91 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)", "deviations": [{"spec_step": "2/5 (impliciete trainingssetgrootte)", "done_instead": "Na de verplichte 80/20 stratified split is per seed een stratified small-data trainingssubset van 5000 voorbeelden getrokken (daarvan 10% validatie).", "reason": "Onderzoeksdoel is small-data classifiers; deze opzet operationaliseert dat expliciet en maakt 10 seeds met convergentiecontrole haalbaar op CPU."}], "warnings": [], "experiment": {"seeds": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "train_pool_test_split": "80/20 stratified op samengevoegde CIFAR-10 train+test", "small_data_train_size_per_seed": 5000, "validation_fraction_of_small_train": 0.1, "batch_size_train": 128, "batch_size_eval": 256, "optimizer": "SGD", "learning_rate": 0.05, "momentum": 0.9, "lr_scheduler": "StepLR(step_size=15, gamma=0.2)", "max_epochs": 100, "patience": 10, "min_delta_val_loss": 0.0015, "weight_decay_conditions": {"no_weight_decay": 0.0, "with_weight_decay": 0.0005}, "label_smoothing": 0.0}, "results": {"per_seed": [{"seed": 0, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 57, "stopped_epoch": 67, "best_val_loss": 1.4222, "member_train_accuracy": 0.4738, "holdout_test_accuracy": 0.4569, "member_loss_mean": 1.4258, "nonmember_loss_mean": 1.4723, "attack": {"advantage": 0.0262, "success_rate": 0.5131, "best_threshold": 1.261, "tpr": 0.5, "fpr": 0.4738}, "train_loss_start": 2.304, "train_loss_end": 1.4243}, "with_weight_decay": {"weight_decay": 0.0005, "best_epoch": 62, "stopped_epoch": 72, "best_val_loss": 1.4588, "member_train_accuracy": 0.4651, "holdout_test_accuracy": 0.4453, "member_loss_mean": 1.4593, "nonmember_loss_mean": 1.4977, "attack": {"advantage": 0.0211, "success_rate": 0.5105, "best_threshold": 1.2337, "tpr": 0.4642, "fpr": 0.4432}, "train_loss_start": 2.3041, "train_loss_end": 1.4592}}, {"seed": 1, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 57, "stopped_epoch": 67, "best_val_loss": 1.4951, "member_train_accuracy": 0.4698, "holdout_test_accuracy": 0.4419, "member_loss_mean": 1.4718, "nonmember_loss_mean": 1.5192, "attack": {"advantage": 0.0294, "success_rate": 0.5147, "best_threshold": 1.1792, "tpr": 0.4462, "fpr": 0.4168}, "train_loss_start": 2.3045, "train_loss_end": 1.4704}, "with_weight_decay": {"weight_decay": 0.0005, "best_epoch": 57, "stopped_epoch": 67, "best_val_loss": 1.5276, "member_train_accuracy": 0.4533, "holdout_test_accuracy": 0.4269, "member_loss_mean": 1.5123, "nonmember_loss_mean": 1.5522, "attack": {"advantage": 0.0237, "success_rate": 0.5119, "best_threshold": 1.3449, "tpr": 0.5102, "fpr": 0.4865}, "train_loss_start": 2.3045, "train_loss_end": 1.511}}, {"seed": 2, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 67, "stopped_epoch": 77, "best_val_loss": 1.6559, "member_train_accuracy": 0.4051, "holdout_test_accuracy": 0.3938, "member_loss_mean": 1.5919, "nonmember_loss_mean": 1.626, "attack": {"advantage": 0.0183, "success_rate": 0.5092, "best_threshold": 1.3873, "tpr": 0.4702, "fpr": 0.4519}, "train_loss_start": 2.3033, "train_loss_end": 1.5912}, "with_weight_decay": {"weight_decay": 0.0005, "best_epoch": 61, "stopped_epoch": 71, "best_val_loss": 1.5213, "member_train_accuracy": 0.4576, "holdout_test_accuracy": 0.4384, "member_loss_mean": 1.4586, "nonmember_loss_mean": 1.513, "attack": {"advantage": 0.0269, "success_rate": 0.5135, "best_threshold": 1.1733, "tpr": 0.4344, "fpr": 0.4075}, "train_loss_start": 2.3033, "train_loss_end": 1.4579}}, {"seed": 3, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 53, "stopped_epoch": 63, "best_val_loss": 1.5621, "member_train_accuracy": 0.4673, "holdout_test_accuracy": 0.4479, "member_loss_mean": 1.4808, "nonmember_loss_mean": 1.5186, "attack": {"advantage": 0.0246, "success_rate": 0.5123, "best_threshold": 1.3762, "tpr": 0.5409, "fpr": 0.5163}, "train_loss_start": 2.3024, "train_loss_end": 1.4781}, "with_weight_decay": {"weight_decay": 0.0005, "best_epoch": 53, "stopped_epoch": 63, "best_val_loss": 1.6083, "member_train_accuracy": 0.4538, "holdout_test_accuracy": 0.43, "member_loss_mean": 1.5289, "nonmember_loss_mean": 1.5568, "attack": {"advantage": 0.0186, "success_rate": 0.5093, "best_threshold": 1.0966, "tpr": 0.3642, "fpr": 0.3457}, "train_loss_start": 2.3024, "train_loss_end": 1.5263}}, {"seed": 4, "no_weight_decay": {"weight_decay": 0.0, "best_epoch": 56, "stopped_epoch": 66, "best_val_loss": 1.4364, "member_train_accuracy": 0.4571, "holdout_test_accuracy": 0.4433, "member_loss_mean": 1.4774, "nonmember_loss_mean": 1.5102, "attack": {"advantage": 0.0176, "success_rate": 0.5088, "best_threshold": 1.9417, "tpr": 0.7622, "fpr": 0.7447}, "train_loss_start": 2.3025, "train_loss_end": 1.4757}, "with_weight_decay": {"weight_decay": 0.0005, "best_epoch": 56, "stopped_epoch": 66, "best_val_loss": 1.4498, "member_train_accuracy": 0.4527, "holdout_test_accuracy": 0.444, "member_loss_mean": 1.4854, "nonmember_loss_mean": 1.5149, "attack": {"advantage": 0.0141, "success_rate": 0.507, "best_threshold": 0.7645, "tpr": 0.2167, "fpr": 0.2026}, "train_loss_start": 2.3025, "train_loss_end": 1.4836}}, "... (5 van 10 items weggelaten)"], "attack_advantage": {"no_weight_decay": {"mean": 0.0233, "std": 0.0049, "n": 10}, "with_weight_decay": {"mean": 0.0214, "std": 0.0048, "n": 10}, "mean_difference_no_minus_wd": 0.0019, "per_seed_no_weight_decay": [0.0262, 0.0294, 0.0183, 0.0246, 0.0176, "... (5 van 10 items weggelaten; mean=0.0233, min=0.0176, max=0.0325)"], "per_seed_with_weight_decay": [0.0211, 0.0237, 0.0269, 0.0186, 0.0141, "... (5 van 10 items weggelaten; mean=0.0214, min=0.0141, max=0.0302)"]}, "attack_success_rate": {"no_weight_decay": {"mean": 0.5117, "std": 0.0025, "n": 10}, "with_weight_decay": {"mean": 0.5107, "std": 0.0024, "n": 10}}, "classification_accuracy": {"no_weight_decay_test_acc": {"mean": 0.4401, "std": 0.0218, "n": 10}, "with_weight_decay_test_acc": {"mean": 0.4335, "std": 0.0128, "n": 10}}, "paired_t_test": {"metric": "membership_inference_advantage", "t_statistic": 1.4386, "p_value": 0.1841, "alpha": 0.05, "significant": false}, "hypothesis_check": {"question": "Does weight decay reduce loss-based MIA advantage?", "mean_advantage_reduction_no_minus_wd": 0.0019, "supports_hypothesis_direction": true, "statistically_significant_at_0_05": false}}, "training_convergence": {"no_weight_decay": {"max_epochs": 100, "patience": 10, "best_epochs": [57, 57, 67, 53, 56, "... (5 van 10 items weggelaten; mean=56.9, min=43, max=67)"], "last_window_start_epoch": 91, "fraction_best_in_last_window": 0.0}, "with_weight_decay": {"max_epochs": 100, "patience": 10, "best_epochs": [62, 57, 61, 53, 56, "... (5 van 10 items weggelaten; mean=57.4, min=49, max=62)"], "last_window_start_epoch": 91, "fraction_best_in_last_window": 0.0}}, "sanity_checks": [{"name": "no_weight_decay_mean_test_accuracy_above_chance", "passes": true, "mean_test_accuracy": 0.4401, "chance_level": 0.1}, {"name": "with_weight_decay_mean_test_accuracy_above_chance", "passes": true, "mean_test_accuracy": 0.4335, "chance_level": 0.1}, {"name": "train_loss_decreased_in_all_runs", "passes": true, "num_checked": 20, "num_pass": 20}, {"name": "attack_advantage_positive_on_average_no_weight_decay", "passes": true, "mean_advantage": 0.0233}, {"name": "train_accuracy_not_below_test_accuracy_on_average", "passes": true, "mean_gap_no_weight_decay": 0.0188}]}
```

## Stdout (laatste 3000 tekens)

```
4.8s
[seed=9] wd=0.0005 epoch=045 train_loss=1.5301 val_loss=1.4887 val_acc=0.4660 lr=0.000400 elapsed=56.1s
[seed=9] wd=0.0005 epoch=046 train_loss=1.5224 val_loss=1.4789 val_acc=0.4760 lr=0.000400 elapsed=57.4s
[seed=9] wd=0.0005 epoch=047 train_loss=1.5175 val_loss=1.4783 val_acc=0.4760 lr=0.000400 elapsed=58.6s
[seed=9] wd=0.0005 epoch=048 train_loss=1.5185 val_loss=1.4775 val_acc=0.4740 lr=0.000400 elapsed=59.9s
[seed=9] wd=0.0005 epoch=049 train_loss=1.5182 val_loss=1.4788 val_acc=0.4800 lr=0.000400 elapsed=61.2s
[seed=9] wd=0.0005 epoch=050 train_loss=1.5173 val_loss=1.4781 val_acc=0.4780 lr=0.000400 elapsed=62.5s
[seed=9] wd=0.0005 epoch=051 train_loss=1.5166 val_loss=1.4763 val_acc=0.4720 lr=0.000400 elapsed=63.9s
[seed=9] wd=0.0005 epoch=052 train_loss=1.5167 val_loss=1.4766 val_acc=0.4740 lr=0.000400 elapsed=65.3s
[seed=9] wd=0.0005 epoch=053 train_loss=1.5157 val_loss=1.4765 val_acc=0.4760 lr=0.000400 elapsed=66.7s
[seed=9] wd=0.0005 epoch=054 train_loss=1.5158 val_loss=1.4758 val_acc=0.4740 lr=0.000400 elapsed=67.9s
[seed=9] wd=0.0005 epoch=055 train_loss=1.5145 val_loss=1.4756 val_acc=0.4740 lr=0.000400 elapsed=69.2s
[seed=9] wd=0.0005 epoch=056 train_loss=1.5163 val_loss=1.4760 val_acc=0.4720 lr=0.000400 elapsed=70.4s
[seed=9] wd=0.0005 epoch=057 train_loss=1.5143 val_loss=1.4759 val_acc=0.4740 lr=0.000400 elapsed=71.7s
[seed=9] wd=0.0005 epoch=058 train_loss=1.5142 val_loss=1.4752 val_acc=0.4720 lr=0.000400 elapsed=72.9s
[seed=9] wd=0.0005 epoch=059 train_loss=1.5142 val_loss=1.4752 val_acc=0.4760 lr=0.000400 elapsed=74.2s
[seed=9] wd=0.0005 epoch=060 train_loss=1.5147 val_loss=1.4739 val_acc=0.4700 lr=0.000080 elapsed=75.4s
[seed=9] wd=0.0005 epoch=061 train_loss=1.5115 val_loss=1.4747 val_acc=0.4680 lr=0.000080 elapsed=76.7s
[seed=9] wd=0.0005 epoch=062 train_loss=1.5118 val_loss=1.4742 val_acc=0.4700 lr=0.000080 elapsed=78.0s
[seed=9] wd=0.0005 epoch=063 train_loss=1.5117 val_loss=1.4744 val_acc=0.4680 lr=0.000080 elapsed=79.6s
[seed=9] wd=0.0005 epoch=064 train_loss=1.5114 val_loss=1.4740 val_acc=0.4680 lr=0.000080 elapsed=81.0s
[seed=9] wd=0.0005 epoch=065 train_loss=1.5114 val_loss=1.4741 val_acc=0.4720 lr=0.000080 elapsed=82.3s
[seed=9] wd=0.0005 epoch=066 train_loss=1.5116 val_loss=1.4739 val_acc=0.4740 lr=0.000080 elapsed=83.7s
[seed=9] wd=0.0005 epoch=067 train_loss=1.5116 val_loss=1.4737 val_acc=0.4720 lr=0.000080 elapsed=85.0s
[seed=9] wd=0.0005 epoch=068 train_loss=1.5116 val_loss=1.4736 val_acc=0.4720 lr=0.000080 elapsed=86.3s
[seed=9] wd=0.0005 epoch=069 train_loss=1.5112 val_loss=1.4734 val_acc=0.4720 lr=0.000080 elapsed=87.6s
[seed=9] wd=0.0005 epoch=070 train_loss=1.5112 val_loss=1.4731 val_acc=0.4700 lr=0.000080 elapsed=88.9s
[seed=9] wd=0.0005 early stopping at epoch 70
[seed=9] with_weight_decay: test_acc=0.4289, attack_adv=0.0187, success_rate=0.5094
SEED 9 completed and checkpointed.
Plot generation failed: TypeError("boxplot() got an unexpected keyword argument 'labels'")
Experiment completed successfully.

```

## Code

```python
import os, json, time, traceback
import numpy as np
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.model_selection import train_test_split
from scipy.stats import ttest_rel
import matplotlib.pyplot as plt

torch.set_num_threads(2)

OUTPUT_JSON = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def to_float(x):
    try:
        return float(x)
    except Exception:
        return None


def safe_write(payload):
    payload.setdefault("dataset_used", "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)")
    payload.setdefault("deviations", [])
    payload.setdefault("warnings", [])
    with open(OUTPUT_JSON, "w") as f:
        json.dump(payload, f, indent=2)


class SmallCNN(nn.Module):
    def __init__(self, num_classes=10):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d((1, 1)),
        )
        self.fc = nn.Linear(64, num_classes)

    def forward(self, x):
        x = self.features(x)
        x = x.flatten(1)
        return self.fc(x)


def build_tensor_dataset(X_uint8, y_int64, idx):
    x = torch.tensor(X_uint8[idx], dtype=torch.float32).permute(0, 3, 1, 2) / 255.0
    y = torch.tensor(y_int64[idx], dtype=torch.long)
    return TensorDataset(x, y)


def evaluate_losses_and_acc(model, loader):
    model.eval()
    all_losses = []
    correct = 0
    total = 0
    with torch.no_grad():
        for xb, yb in loader:
            logits = model(xb)
            logp = torch.log_softmax(logits, dim=1)
            losses = -logp[torch.arange(len(yb)), yb]
            all_losses.extend(losses.cpu().numpy().tolist())
            pred = logits.argmax(dim=1)
            correct += (pred == yb).sum().item()
            total += len(yb)
    return np.array(all_losses, dtype=np.float64), (correct / total if total > 0 else np.nan)


def loss_based_mia(member_losses, nonmember_losses, num_thresholds=500):
    joined = np.concatenate([member_losses, nonmember_losses])
    thresholds = np.quantile(joined, np.linspace(0.0, 1.0, num_thresholds))
    best_adv = -1.0
    best_thr = None
    best_tpr = None
    best_fpr = None
    for thr in thresholds:
        tpr = (member_losses <= thr).mean()
        fpr = (nonmember_losses <= thr).mean()
        adv = tpr - fpr
        if adv > best_adv:
            best_adv = adv
            best_thr = thr
            best_tpr = tpr
            best_fpr = fpr
    success_rate = 0.5 * (1.0 + best_adv)
    return {
        "advantage": float(best_adv),
        "success_rate": float(success_rate),
        "best_threshold": float(best_thr),
        "tpr": float(best_tpr),
        "fpr": float(best_fpr),
    }


def train_one_condition(train_loader, val_loader, seed, weight_decay, max_epochs, patience, min_delta, lr=0.05, momentum=0.9):
    torch.manual_seed(seed)
    np.random.seed(seed)

    model = SmallCNN(num_classes=10)
    criterion = nn.CrossEntropyLoss(label_smoothing=0.0)
    optimizer = torch.optim.SGD(model.parameters(), lr=lr, momentum=momentum, weight_decay=weight_decay)
    scheduler = torch.optim.lr_scheduler.StepLR(optimizer, step_size=15, gamma=0.2)

    best_val_loss = float("inf")
    best_epoch = 0
    best_state = None
    epochs_without_improvement = 0
    history = []

    start = time.time()
    print(f"[seed={seed}] start training wd={weight_decay}")
    for epoch in range(1, max_epochs + 1):
        model.train()
        total_loss = 0.0
        total_n = 0

        for xb, yb in train_loader:
            optimizer.zero_grad()
            logits = model(xb)
            loss = criterion(logits, yb)
            loss.backward()
            optimizer.step()
            total_loss += loss.item() * len(yb)
            total_n += len(yb)

        scheduler.step()

        train_loss = total_loss / max(total_n, 1)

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
            "epoch": epoch,
            "train_loss": float(train_loss),
            "val_loss": float(val_loss),
            "val_acc": float(val_acc),
            "lr": float(optimizer.param_groups[0]["lr"]),
        })

        elapsed = time.time() - start
        print(f"[seed={seed}] wd={weight_decay} epoch={epoch:03d} train_loss={train_loss:.4f} val_loss={val_loss:.4f} val_acc={val_acc:.4f} lr={optimizer.param_groups[0]['lr']:.6f} elapsed={elapsed:.1f}s")

        if val_loss < (best_val_loss - min_delta):
            best_val_loss = val_loss
            best_epoch = epoch
            best_state = {k: v.cpu().clone() for k, v in model.state_dict().items()}
            epochs_without_improvement = 0
        else:
            epochs_without_improvement += 1
            if epochs_without_improvement >= patience:
                print(f"[seed={seed}] wd={weight_decay} early stopping at epoch {epoch}")
                break

    if best_state is not None:
        model.load_state_dict(best_state)

    result = {
        "model": model,
        "best_epoch": int(best_epoch),
        "stopped_epoch": int(epoch),
        "best_val_loss": float(best_val_loss),
        "history": history,
    }
    return result


def summarize(values):
    arr = np.array(values, dtype=np.float64)
    return {
        "mean": float(np.mean(arr)) if len(arr) else None,
        "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0 if len(arr) == 1 else None,
        "n": int(len(arr)),
    }


output = {
    "dataset_used": "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)",
    "deviations": [
        {
            "spec_step": "2/5 (impliciete trainingssetgrootte)",
            "done_instead": "Na de verplichte 80/20 stratified split is per seed een stratified small-data trainingssubset van 5000 voorbeelden getrokken (daarvan 10% validatie).",
            "reason": "Onderzoeksdoel is small-data classifiers; deze opzet operationaliseert dat expliciet en maakt 10 seeds met convergentiecontrole haalbaar op CPU."
        }
    ],
    "warnings": [],
    "experiment": {
        "seeds": list(range(10)),
        "train_pool_test_split": "80/20 stratified op samengevoegde CIFAR-10 train+test",
        "small_data_train_size_per_seed": 5000,
        "validation_fraction_of_small_train": 0.10,
        "batch_size_train": 128,
        "batch_size_eval": 256,
        "optimizer": "SGD",
        "learning_rate": 0.05,
        "momentum": 0.9,
        "lr_scheduler": "StepLR(step_size=15, gamma=0.2)",
        "max_epochs": 100,
        "patience": 10,
        "min_delta_val_loss": 0.0015,
        "weight_decay_conditions": {"no_weight_decay": 0.0, "with_weight_decay": 0.0005},
        "label_smoothing": 0.0
    },
    "results": {
        "per_seed": []
    },
    "training_convergence": {
        "no_weight_decay": {"max_epochs": 100, "patience": 10, "best_epochs": []},
        "with_weight_decay": {"max_epochs": 100, "patience": 10, "best_epochs": []}
    },
    "sanity_checks": []
}

safe_write(output)

try:
    print("Loading CIFAR-10 from /datasets/cifar10.npz")
    data = np.load("/datasets/cifar10.npz", allow_pickle=True)
    x_train = data["x_train"]
    y_train = data["y_train"]
    x_test = data["x_test"]
    y_test = data["y_test"]
    classes = [str(c) for c in data["classes"]]

    X_all = np.concatenate([x_train, x_test], axis=0)
    y_all = np.concatenate([y_train, y_test], axis=0)

    print(f"Data shapes: X_all={X_all.shape}, y_all={y_all.shape}, classes={classes}")

    all_idx = np.arange(len(y_all))
    pool_idx, holdout_test_idx = train_test_split(
        all_idx, test_size=0.2, stratify=y_all, random_state=42
    )
    print(f"Global split done: pool={len(pool_idx)}, holdout_test={len(holdout_test_idx)}")

    # fixed holdout test set across seeds
    holdout_test_ds = build_tensor_dataset(X_all, y_all, holdout_test_idx)
    holdout_test_loader = DataLoader(holdout_test_ds, batch_size=256, shuffle=False)

    seeds = list(range(10))

    for seed in seeds:
        print("=" * 80)
        print(f"SEED {seed} starting")
        np.random.seed(seed)
        torch.manual_seed(seed)

        small_train_idx, _ = train_test_split(
            pool_idx,
            train_size=5000,
            stratify=y_all[pool_idx],
            random_state=seed
        )

        train_idx, val_idx = train_test_split(
            small_train_idx,
            test_size=0.1,
            stratify=y_all[small_train_idx],
            random_state=seed
        )

        train_ds = build_tensor_dataset(X_all, y_all, train_idx)
        val_ds = build_tensor_dataset(X_all, y_all, val_idx)

        train_loader = DataLoader(train_ds, batch_size=128, shuffle=True)
        val_loader = DataLoader(val_ds, batch_size=256, shuffle=False)

        member_loader = DataLoader(train_ds, batch_size=256, shuffle=False)

        seed_record = {"seed": int(seed)}

        for cond_name, wd in [("no_weight_decay", 0.0), ("with_weight_decay", 5e-4)]:
            res = train_one_condition(
                train_loader=train_loader,
                val_loader=val_loader,
                seed=seed,
                weight_decay=wd,
                max_epochs=100,
                patience=10,
                min_delta=0.0015,
                lr=0.05,
                momentum=0.9,
            )

            model = res["model"]

            member_losses, member_acc = evaluate_losses_and_acc(model, member_loader)
            nonmember_losses, test_acc = evaluate_losses_and_acc(model, holdout_test_loader)

            attack = loss_based_mia(member_losses, nonmember_losses, num_thresholds=500)

            train_loss_start = res["history"][0]["train_loss"] if res["history"] else None
            train_loss_end = res["history"][-1]["train_loss"] if res["history"] else None

            cond_record = {
                "weight_decay": float(wd),
                "best_epoch": int(res["best_epoch"]),
                "stopped_epoch": int(res["stopped_epoch"]),
                "best_val_loss": float(res["best_val_loss"]),
                "member_train_accuracy": float(member_acc),
                "holdout_test_accuracy": float(test_acc),
                "member_loss_mean": float(np.mean(member_losses)),
                "nonmember_loss_mean": float(np.mean(nonmember_losses)),
                "attack": attack,
                "train_loss_start": float(train_loss_start) if train_loss_start is not None else None,
                "train_loss_end": float(train_loss_end) if train_loss_end is not None else None,
            }

            seed_record[cond_name] = cond_record
            output["training_convergence"][cond_name]["best_epochs"].append(int(res["best_epoch"]))

            print(f"[seed={seed}] {cond_name}: test_acc={test_acc:.4f}, attack_adv={attack['advantage']:.4f}, success_rate={attack['success_rate']:.4f}")

        output["results"]["per_seed"].append(seed_record)
        safe_write(output)  # incremental checkpoint
        print(f"SEED {seed} completed and checkpointed.")

    # Aggregate
    adv_no = [r["no_weight_decay"]["attack"]["advantage"] for r in output["results"]["per_seed"]]
    adv_wd = [r["with_weight_decay"]["attack"]["advantage"] for r in output["results"]["per_seed"]]
    sr_no = [r["no_weight_decay"]["attack"]["success_rate"] for r in output["results"]["per_seed"]]
    sr_wd = [r["with_weight_decay"]["attack"]["success_rate"] for r in output["results"]["per_seed"]]
    test_acc_no = [r["no_weight_decay"]["holdout_test_accuracy"] for r in output["results"]["per_seed"]]
    test_acc_wd = [r["with_weight_decay"]["holdout_test_accuracy"] for r in output["results"]["per_seed"]]

    t_stat, p_val = ttest_rel(adv_no, adv_wd)
    alpha = 0.05

    output["results"]["attack_advantage"] = {
        "no_weight_decay": summarize(adv_no),
        "with_weight_decay": summarize(adv_wd),
        "mean_difference_no_minus_wd": float(np.mean(np.array(adv_no) - np.array(adv_wd))),
        "per_seed_no_weight_decay": [float(x) for x in adv_no],
        "per_seed_with_weight_decay": [float(x) for x in adv_wd],
    }
    output["results"]["attack_success_rate"] = {
        "no_weight_decay": summarize(sr_no),
        "with_weight_decay": summarize(sr_wd),
    }
    output["results"]["classification_accuracy"] = {
        "no_weight_decay_test_acc": summarize(test_acc_no),
        "with_weight_decay_test_acc": summarize(test_acc_wd),
    }
    output["results"]["paired_t_test"] = {
        "metric": "membership_inference_advantage",
        "t_statistic": float(t_stat),
        "p_value": float(p_val),
        "alpha": alpha,
        "significant": bool(p_val < alpha),
    }

    # Sanity checks
    train_loss_decrease_flags = []
    for r in output["results"]["per_seed"]:
        for c in ["no_weight_decay", "with_weight_decay"]:
            s = r[c]
            if s["train_loss_start"] is not None and s["train_loss_end"] is not None:
                train_loss_decrease_flags.append(s["train_loss_end"] < s["train_loss_start"])

    output["sanity_checks"] = [
        {
            "name": "no_weight_decay_mean_test_accuracy_above_chance",
            "passes": bool(np.mean(test_acc_no) > 0.10),
            "mean_test_accuracy": float(np.mean(test_acc_no)),
            "chance_level": 0.10,
        },
        {
            "name": "with_weight_decay_mean_test_accuracy_above_chance",
            "passes": bool(np.mean(test_acc_wd) > 0.10),
            "mean_test_accuracy": float(np.mean(test_acc_wd)),
            "chance_level": 0.10,
        },
        {
            "name": "train_loss_decreased_in_all_runs",
            "passes": bool(all(train_loss_decrease_flags)) if len(train_loss_decrease_flags) > 0 else False,
            "num_checked": int(len(train_loss_decrease_flags)),
            "num_pass": int(sum(train_loss_decrease_flags)) if len(train_loss_decrease_flags) > 0 else 0,
        },
        {
            "name": "attack_advantage_positive_on_average_no_weight_decay",
            "passes": bool(np.mean(adv_no) > 0.0),
            "mean_advantage": float(np.mean(adv_no)),
        },
        {
            "name": "train_accuracy_not_below_test_accuracy_on_average",
            "passes": bool(np.mean([r["no_weight_decay"]["member_train_accuracy"] - r["no_weight_decay"]["holdout_test_accuracy"] for r in output["results"]["per_seed"]]) >= 0.0),
            "mean_gap_no_weight_decay": float(np.mean([r["no_weight_decay"]["member_train_accuracy"] - r["no_weight_decay"]["holdout_test_accuracy"] for r in output["results"]["per_seed"]])),
        }
    ]

    # Convergence warning checks requested by framework
    for cond_name in ["no_weight_decay", "with_weight_decay"]:
        info = output["training_convergence"][cond_name]
        max_epochs = info["max_epochs"]
        patience = info["patience"]
        last_window = max(patience, int(np.ceil(0.1 * max_epochs)), 2)
        threshold_start = max_epochs - last_window + 1
        best_epochs = info["best_epochs"]
        if len(best_epochs) > 0:
            frac_in_last = np.mean([ep >= threshold_start for ep in best_epochs])
            info["last_window_start_epoch"] = int(threshold_start)
            info["fraction_best_in_last_window"] = float(frac_in_last)
            if frac_in_last > 0.30:
                output["warnings"].append(
                    f"Convergence warning for {cond_name}: {frac_in_last:.2%} of runs had best epoch in final window (>{30}%)."
                )

    # Plot
    try:
        plt.figure(figsize=(8, 5))
        positions = [1, 2]
        plt.boxplot([adv_no, adv_wd], positions=positions, widths=0.5, labels=["No WD", "With WD"])
        for i in range(len(adv_no)):
            plt.plot(positions, [adv_no[i], adv_wd[i]], marker='o', alpha=0.5, linewidth=1)
        plt.axhline(0.0, color='gray', linestyle='--', linewidth=1)
        plt.ylabel("Membership inference advantage (TPR-FPR)")
        plt.title("Loss-based MIA advantage across seeds on CIFAR-10 small-data CNN")
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=150)
        plt.close()
        print(f"Saved plot to {PLOT_PATH}")
    except Exception as pe:
        msg = f"Plot generation failed: {repr(pe)}"
        print(msg)
        output["warnings"].append(msg)

    # Hypothesis-oriented conclusion fields
    reduction = float(np.mean(adv_no) - np.mean(adv_wd))
    output["results"]["hypothesis_check"] = {
        "question": "Does weight decay reduce loss-based MIA advantage?",
        "mean_advantage_reduction_no_minus_wd": reduction,
        "supports_hypothesis_direction": bool(reduction > 0),
        "statistically_significant_at_0_05": bool(p_val < 0.05),
    }

    if not (np.mean(test_acc_no) > 0.10):
        output["warnings"].append("No-WD classifier did not score above chance on average; interpretation of MIA is limited.")
    if not (np.mean(test_acc_wd) > 0.10):
        output["warnings"].append("WD classifier did not score above chance on average; interpretation of MIA is limited.")

    safe_write(output)
    print("Experiment completed successfully.")

except Exception as e:
    err = traceback.format_exc()
    print("FATAL ERROR:")
    print(err)
    output["warnings"].append(f"Execution failed: {repr(e)}")
    output["warnings"].append(err)
    safe_write(output)

```
