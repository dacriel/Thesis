# Eenheid 48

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

**Hypothese:** Exploring multiple weight decay strengths (e.g., 0, 1e-5, 1e-4, 1e-3, 1e-2) will clarify the relationship between weight decay magnitude and adversary's advantage in loss-based membership inference attacks, thus explaining the previous null result.

**Onderzoeksvraag:** What is the relationship between varying weight decay magnitudes and the adversary's advantage in loss-based membership inference attacks?

**Uitvoering geslaagd:** False (pogingen: 1)

**Laatste fout:** [GESTOPT] Het script is na 1818.6s door jou gestopt.

LAATSTE STDOUT-REGELS:
[INFO] START SEED 6
[INFO] seed=6 condition=wd_0 wd=0.0
[seed=6] train start wd=0.0
[seed=6] wd=0.0 ep=001 lr=0.10000 train_loss=2.0407 val_loss=2.2521 val_acc=0.1583 ep_sec=3.9 total_sec=3.9
[seed=6] wd=0.0 ep=002 lr=0.09993 train_loss=1.7428 val_loss=6.0308 val_acc=0.1217 ep_sec=3.9 total_sec=7.8
[seed=6] wd=0.0 ep=003 lr=0.09973 train_loss=1.5942 val_loss=3.9061 val_acc=0.1608 ep_sec=3.9 total_sec=11.7
[seed=6] wd=0.0 ep=004 lr=0.09938 train_loss=1.5000 val_loss=6.3261 val_acc=0.1425 ep_sec=3.9 total_sec=15.6
[seed=6] wd=0.0 ep=005 lr=0.09891 train_loss=1.4280 val_loss=2.2983 val_acc=0.3167 ep_sec=3.9 total_sec=19.5
[seed=6] wd=0.0 ep=006 lr=0.09830 train_loss=1.3497 val_loss=3.2126 val_acc=0.1942 ep_sec=4.0 total_sec=23.5
[seed=6] wd=0.0 ep=007 lr=0.09755 train_loss=1.3316 val_loss=2.8876 val_acc=0.2533 ep_sec=3.9 total_sec=27.4
[seed=6] wd=0.0 ep=008 lr=0.09668 train_loss=1.2634 val_loss=4.4170 val_acc=0.2183 ep_sec=3.9 total_sec=31.3
[seed=6] wd=0.0 early-stop at epoch 8
[INFO] seed=6 wd_0: test_acc=0.1675, attack_adv=-0.0020, success_rate=0.4990, best_epoch=1
[INFO] seed=6 condition=wd_1e_5 wd=1e-05
[seed=6] train start wd=1e-05
[seed=6] wd=1e-05 ep=001 lr=0.10000 train_loss=2.0384 val_loss=2.5256 val_acc=0.0933 ep_sec=3.9 total_sec=3.9
[seed=6] wd=1e-05 ep=002 lr=0.09993 train_loss=1.7324 val_loss=3.6294 val_acc=0.1725 ep_sec=4.0 total_sec=7.9
[seed=6] wd=1e-05 ep=003 lr=0.09973 train_loss=1.

## Specificatie: stappen

1. 1. Laad CIFAR-10 uit de voorgeïnstalleerde kopie (/datasets/cifar10.npz).
2. 2. Splits de dataset in een trainingsset (80%) en testset (20%) met stratificatie per klasse, gebruikmakend van de instellingen split_seed=42 en validatie_seed=123 voor replicatieconsistente splitsingen.
3. 3. Implementeer een simpel CNN-model met 3 convolutionele lagen, batch-norm, ReLU, pooling, en een afsluitende fully-connected laag.
4. 4. Stel vijf trainingsconfiguraties op: zonder weight decay en met weight decay factoren 0.00001, 0.0001, 0.001, 0.01.
5. 5. Train elk model apart tot convergentie met early stopping op een validatieset dat 10% van de trainingsdata gebruikt, waarbij de beste validatie-epoch per run wordt gerapporteerd en verzameld. Zorg dat geen run tot aan het plafond van 60 epochs komt, door early stopping met patience 7 en min_delta 0.02 toe te passen.
6. 6. Ontwikkel een loss-based membership inference attacker die voor elk model de membership inference uitvoert door gebruik te maken van de loss-waarden. Kalibreer de threshold voor maximum advantage tussen member-train-losses en validation-losses. Evalueer met member-train-losses versus holdout-test-losses.
7. 7. Bereken de success rate (advantage) van de aanval voor elk van de weight decay configuraties.
8. 8. Herhaal alle experimenten voor 10 verschillende initializer-seeds om variantie te meten (gebruik de zaden [0-9]).
9. 9. Voer een ANOVA-test uit tussen de success rates van de modellen voor statistische verschillen door rekening te houden met meerdere comparisons. Zo nodig, pas post-hoc tests zoals de Tukey HSD-test toe, met een alpha van 0.05 (eventueel aangepast voor meervoudige vergelijkingen).
10. 10. Controleer na het experiment dat de modellen zonder weight decay duidelijk beter dan kans scoren op de classificatietaak, om te verifiëren dat het model zinvol is en convergentie is bereikt.

**Verwachte output:** Een set van vijftien membership inference attack success rates (advantage waarden) voor de vijf weight decay-configuraties, verspreid over 10 seeds, met statistische vergelijkingen tussen deze waarden.

**Dataset (motivatie):** The hypothesis relates directly to adversarial attacks on real-world image classifiers, for which authentic image data (CIFAR-10) is essential to measure model performance and attack efficacy meaningfully.

## Output (output.json, lange lijsten ingekort)

```json
(geen output)
```

## Stdout (laatste 3000 tekens)

```
l_acc=0.1183 ep_sec=3.9 total_sec=7.7
[seed=5] wd=0.01 ep=003 lr=0.09973 train_loss=1.6677 val_loss=2.9581 val_acc=0.1517 ep_sec=3.9 total_sec=11.6
[seed=5] wd=0.01 ep=004 lr=0.09938 train_loss=1.5833 val_loss=1.8688 val_acc=0.2933 ep_sec=3.9 total_sec=15.5
[seed=5] wd=0.01 ep=005 lr=0.09891 train_loss=1.5274 val_loss=1.9282 val_acc=0.2933 ep_sec=3.9 total_sec=19.4
[seed=5] wd=0.01 ep=006 lr=0.09830 train_loss=1.4990 val_loss=2.8655 val_acc=0.2050 ep_sec=3.9 total_sec=23.3
[seed=5] wd=0.01 ep=007 lr=0.09755 train_loss=1.5041 val_loss=2.3611 val_acc=0.2317 ep_sec=4.1 total_sec=27.4
[seed=5] wd=0.01 ep=008 lr=0.09668 train_loss=1.4226 val_loss=4.4097 val_acc=0.1233 ep_sec=3.9 total_sec=31.3
[seed=5] wd=0.01 ep=009 lr=0.09568 train_loss=1.4578 val_loss=5.2130 val_acc=0.1700 ep_sec=3.9 total_sec=35.2
[seed=5] wd=0.01 ep=010 lr=0.09455 train_loss=1.4451 val_loss=3.1536 val_acc=0.2125 ep_sec=3.9 total_sec=39.1
[seed=5] wd=0.01 ep=011 lr=0.09330 train_loss=1.4157 val_loss=4.3814 val_acc=0.1283 ep_sec=3.9 total_sec=43.0
[seed=5] wd=0.01 early-stop at epoch 11
[INFO] seed=5 wd_1e_2: test_acc=0.2942, attack_adv=-0.0022, success_rate=0.4989, best_epoch=4
[INFO] SEED 5 complete and checkpointed
==========================================================================================
[INFO] START SEED 6
[INFO] seed=6 condition=wd_0 wd=0.0
[seed=6] train start wd=0.0
[seed=6] wd=0.0 ep=001 lr=0.10000 train_loss=2.0407 val_loss=2.2521 val_acc=0.1583 ep_sec=3.9 total_sec=3.9
[seed=6] wd=0.0 ep=002 lr=0.09993 train_loss=1.7428 val_loss=6.0308 val_acc=0.1217 ep_sec=3.9 total_sec=7.8
[seed=6] wd=0.0 ep=003 lr=0.09973 train_loss=1.5942 val_loss=3.9061 val_acc=0.1608 ep_sec=3.9 total_sec=11.7
[seed=6] wd=0.0 ep=004 lr=0.09938 train_loss=1.5000 val_loss=6.3261 val_acc=0.1425 ep_sec=3.9 total_sec=15.6
[seed=6] wd=0.0 ep=005 lr=0.09891 train_loss=1.4280 val_loss=2.2983 val_acc=0.3167 ep_sec=3.9 total_sec=19.5
[seed=6] wd=0.0 ep=006 lr=0.09830 train_loss=1.3497 val_loss=3.2126 val_acc=0.1942 ep_sec=4.0 total_sec=23.5
[seed=6] wd=0.0 ep=007 lr=0.09755 train_loss=1.3316 val_loss=2.8876 val_acc=0.2533 ep_sec=3.9 total_sec=27.4
[seed=6] wd=0.0 ep=008 lr=0.09668 train_loss=1.2634 val_loss=4.4170 val_acc=0.2183 ep_sec=3.9 total_sec=31.3
[seed=6] wd=0.0 early-stop at epoch 8
[INFO] seed=6 wd_0: test_acc=0.1675, attack_adv=-0.0020, success_rate=0.4990, best_epoch=1
[INFO] seed=6 condition=wd_1e_5 wd=1e-05
[seed=6] train start wd=1e-05
[seed=6] wd=1e-05 ep=001 lr=0.10000 train_loss=2.0384 val_loss=2.5256 val_acc=0.0933 ep_sec=3.9 total_sec=3.9
[seed=6] wd=1e-05 ep=002 lr=0.09993 train_loss=1.7324 val_loss=3.6294 val_acc=0.1725 ep_sec=4.0 total_sec=7.9
[seed=6] wd=1e-05 ep=003 lr=0.09973 train_loss=1.5759 val_loss=5.7501 val_acc=0.1842 ep_sec=3.8 total_sec=11.8
[seed=6] wd=1e-05 ep=004 lr=0.09938 train_loss=1.5005 val_loss=2.3060 val_acc=0.2383 ep_sec=3.9 total_sec=15.7
[seed=6] wd=1e-05 ep=005 lr=0.09891 train_loss=1.4131 val_loss=2.0487 val_acc=0.3092 ep_sec=3.9 total_sec=19.6

```

## Code

```python
import os, json, time, traceback
import numpy as np
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader, Subset
from sklearn.model_selection import train_test_split
from scipy.stats import f_oneway, levene, ttest_rel, tukey_hsd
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


def holm_correction(pvals_dict, alpha=0.05):
    items = list(pvals_dict.items())
    items_sorted = sorted(items, key=lambda kv: kv[1])
    m = len(items_sorted)
    out = {}
    any_previous_fail = False
    for i, (name, p) in enumerate(items_sorted):
        thr = alpha / (m - i)
        if any_previous_fail:
            reject = False
        else:
            reject = bool(p <= thr)
            if not reject:
                any_previous_fail = True
        out[name] = {
            "raw_p_value": float(p),
            "holm_threshold": float(thr),
            "reject": bool(reject),
        }
    return out


output = {
    "dataset_used": "echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)",
    "deviations": [
        {
            "spec_step": "2 & 5",
            "done_instead": "Na de verplichte 80/20-split op alle 60k beelden is binnen de train-pool een gestratificeerde small-data subset genomen (1200 per klasse; totaal 12k), daarna 10% validatie uit die subset.",
            "reason": "Onderzoeksdoel is expliciet small-data classifiers; dit verhoogt meetbare MIA-kwetsbaarheid en houdt 5 condities x 10 seeds met convergentiecontrole uitvoerbaar op CPU binnen redelijke tijd."
        }
    ],
    "warnings": [],
    "experiment": {
        "seeds": list(range(10)),
        "split": {
            "global_train_test": "80/20 stratified over samengevoegde CIFAR-10 (60k)",
            "small_data_subset_from_train_pool": "1200 per klasse (12k totaal), stratified",
            "validation": "10% stratified van de small-data train-pool",
            "global_split_random_state": 42,
            "small_data_subset_seed": 777,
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
            "wd_0": 0.0,
            "wd_1e_5": 1e-5,
            "wd_1e_4": 1e-4,
            "wd_1e_3": 1e-3,
            "wd_1e_2": 1e-2,
        },
        "attack": {
            "type": "loss-threshold membership inference",
            "threshold_calibration": "max advantage on member-train-losses vs validation-losses",
            "evaluation": "member-train-losses vs holdout-test-losses",
            "threshold_grid_quantiles": 500,
        },
        "statistics": {
            "alpha": 0.05,
            "omnibus": "one-way ANOVA on per-seed advantages across 5 weight-decay conditions",
            "post_hoc": "Tukey HSD (if ANOVA significant), plus Holm-corrected paired t-tests vs wd_0",
        }
    },
    "dataset_inspection": {},
    "results": {
        "per_seed": []
    },
    "training_convergence": {
        "wd_0": {"max_epochs": 60, "patience": 7, "best_epochs": []},
        "wd_1e_5": {"max_epochs": 60, "patience": 7, "best_epochs": []},
        "wd_1e_4": {"max_epochs": 60, "patience": 7, "best_epochs": []},
        "wd_1e_3": {"max_epochs": 60, "patience": 7, "best_epochs": []},
        "wd_1e_2": {"max_epochs": 60, "patience": 7, "best_epochs": []},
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

    print("[INFO] Build stratified 80/20 split, then small-data subset, then 10% validation")
    idx_all = np.arange(len(y_all))
    train_pool_idx, holdout_test_idx = train_test_split(
        idx_all,
        test_size=0.2,
        stratify=y_all,
        random_state=42,
    )

    rng_subset = np.random.default_rng(777)
    small_pool = []
    for c in np.unique(y_all):
        c_idx = train_pool_idx[y_all[train_pool_idx] == c]
        # 1200 per class from train_pool
        sampled = rng_subset.choice(c_idx, size=1200, replace=False)
        small_pool.append(sampled)
    small_pool_idx = np.concatenate(small_pool)

    train_idx, val_idx = train_test_split(
        small_pool_idx,
        test_size=0.1,
        stratify=y_all[small_pool_idx],
        random_state=123,
    )

    output["dataset_inspection"]["split_sizes"] = {
        "global_train_pool_80pct": int(len(train_pool_idx)),
        "small_data_pool_total": int(len(small_pool_idx)),
        "train_for_fitting": int(len(train_idx)),
        "validation": int(len(val_idx)),
        "holdout_test": int(len(holdout_test_idx)),
    }
    safe_write(output)

    print("[INFO] Convert images to float tensors once (cache in-memory)")
    X_tensor = torch.tensor(X_all, dtype=torch.float32).permute(0, 3, 1, 2) / 255.0
    y_tensor = torch.tensor(y_all, dtype=torch.long)

    base_ds = TensorDataset(X_tensor, y_tensor)
    train_ds = Subset(base_ds, train_idx.tolist())
    val_ds = Subset(base_ds, val_idx.tolist())
    test_ds = Subset(base_ds, holdout_test_idx.tolist())

    train_loader_eval = DataLoader(train_ds, batch_size=output["experiment"]["batch_size_eval"], shuffle=False)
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
    conds = [(k, v) for k, v in output["experiment"]["weight_decay_conditions"].items()]

    for seed in seeds:
        print("=" * 90)
        print(f"[INFO] START SEED {seed}")
        seed_record = {"seed": int(seed)}

        for cond_name, wd in conds:
            print(f"[INFO] seed={seed} condition={cond_name} wd={wd}")
            res = train_one_model(train_ds, val_loader_eval, seed, wd, cfg)
            model = res["model"]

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

            tmp = output["results"].get("per_seed", [])
            if len(tmp) > 0 and tmp[-1].get("seed") == seed:
                tmp[-1] = seed_record
            else:
                tmp.append(seed_record)
            output["results"]["per_seed"] = tmp
            safe_write(output)

        tmp = output["results"].get("per_seed", [])
        if len(tmp) > 0 and tmp[-1].get("seed") == seed:
            tmp[-1] = seed_record
        else:
            tmp.append(seed_record)
        output["results"]["per_seed"] = tmp
        safe_write(output)
        print(f"[INFO] SEED {seed} complete and checkpointed")

    per_seed = output["results"]["per_seed"]
    cond_names = [k for k, _ in conds]

    adv_by_cond = {c: [r[c]["attack_evaluation"]["advantage"] for r in per_seed] for c in cond_names}
    sr_by_cond = {c: [r[c]["attack_evaluation"]["success_rate"] for r in per_seed] for c in cond_names}
    te_by_cond = {c: [r[c]["test_acc"] for r in per_seed] for c in cond_names}
    tr_by_cond = {c: [r[c]["train_acc_member_set"] for r in per_seed] for c in cond_names}

    output["results"]["attack_advantage"] = {
        "per_condition_summary": {c: summarize(adv_by_cond[c]) for c in cond_names},
        "per_seed_by_condition": {c: [float(x) for x in adv_by_cond[c]] for c in cond_names},
        "baseline_advantage_no_weight_decay_mean": float(np.mean(adv_by_cond["wd_0"])),
    }
    output["results"]["attack_success_rate"] = {
        "per_condition_summary": {c: summarize(sr_by_cond[c]) for c in cond_names},
        "per_seed_by_condition": {c: [float(x) for x in sr_by_cond[c]] for c in cond_names},
    }
    output["results"]["classification_accuracy"] = {
        "test_accuracy_per_condition": {c: summarize(te_by_cond[c]) for c in cond_names},
        "train_accuracy_per_condition": {c: summarize(tr_by_cond[c]) for c in cond_names},
    }

    # Omnibus ANOVA + assumption check
    anova_stat, anova_p = f_oneway(*[np.array(adv_by_cond[c], dtype=np.float64) for c in cond_names])
    lev_stat, lev_p = levene(*[np.array(adv_by_cond[c], dtype=np.float64) for c in cond_names], center='median')

    output["results"]["anova"] = {
        "metric": "attack advantage",
        "alpha": 0.05,
        "f_statistic": float(anova_stat),
        "p_value": float(anova_p),
        "significant": bool(anova_p < 0.05),
        "levene_homoscedasticity": {
            "statistic": float(lev_stat),
            "p_value": float(lev_p),
            "passes_alpha_0_05": bool(lev_p >= 0.05)
        }
    }

    # Tukey HSD if significant
    if anova_p < 0.05:
        tuk = tukey_hsd(*[np.array(adv_by_cond[c], dtype=np.float64) for c in cond_names])
        # matrix i,j with p-values and confidence intervals (via statistic/pvalue only exposed)
        tukey_pairs = []
        for i in range(len(cond_names)):
            for j in range(i + 1, len(cond_names)):
                tukey_pairs.append({
                    "group_i": cond_names[i],
                    "group_j": cond_names[j],
                    "mean_diff_i_minus_j": float(np.mean(np.array(adv_by_cond[cond_names[i]]) - np.array(adv_by_cond[cond_names[j]]))),
                    "p_value": float(tuk.pvalue[i, j]),
                    "significant_alpha_0_05": bool(tuk.pvalue[i, j] < 0.05),
                })
        output["results"]["post_hoc_tukey_hsd"] = {
            "performed": True,
            "pairs": tukey_pairs
        }
    else:
        output["results"]["post_hoc_tukey_hsd"] = {
            "performed": False,
            "reason": "ANOVA not significant at alpha=0.05"
        }

    # Additional paired comparisons vs baseline with Holm correction
    raw_p = {}
    paired_details = {}
    for c in cond_names:
        if c == "wd_0":
            continue
        t_stat, p_val = ttest_rel(adv_by_cond["wd_0"], adv_by_cond[c])
        raw_p[f"wd_0_vs_{c}"] = float(p_val)
        paired_details[f"wd_0_vs_{c}"] = {
            "t_statistic": float(t_stat),
            "raw_p_value": float(p_val),
            "mean_diff_wd0_minus_other": float(np.mean(np.array(adv_by_cond["wd_0"]) - np.array(adv_by_cond[c]))),
        }
    holm = holm_correction(raw_p, alpha=0.05)
    for k in paired_details:
        paired_details[k]["holm"] = holm[k]

    output["results"]["paired_posthoc_vs_baseline"] = {
        "method": "paired t-tests + Holm correction",
        "alpha": 0.05,
        "comparisons": paired_details
    }

    # Hypothesis-oriented summary
    wd_values = np.array([output["experiment"]["weight_decay_conditions"][c] for c in cond_names], dtype=np.float64)
    mean_adv = np.array([np.mean(adv_by_cond[c]) for c in cond_names], dtype=np.float64)
    # Spearman without extra import: rank via argsort twice then Pearson
    ranks_wd = np.argsort(np.argsort(wd_values))
    ranks_adv = np.argsort(np.argsort(mean_adv))
    corr = np.corrcoef(ranks_wd, ranks_adv)[0, 1]

    output["results"]["hypothesis_check"] = {
        "research_question": "What is the relationship between weight decay magnitude and loss-based MIA advantage?",
        "mean_advantage_per_condition": {c: float(np.mean(adv_by_cond[c])) for c in cond_names},
        "spearman_like_rank_correlation_wd_vs_mean_adv": float(corr),
        "anova_significant": bool(anova_p < 0.05),
    }

    # Convergence + checks
    loss_decrease_flags = []
    reached_ceiling_flags = []
    for r in per_seed:
        for c in cond_names:
            ls = r[c]["train_loss_start"]
            le = r[c]["train_loss_end"]
            if ls is not None and le is not None:
                loss_decrease_flags.append(le < ls)
            reached_ceiling_flags.append(r[c]["stopped_epoch"] >= output["experiment"]["max_epochs"])

    output["sanity_checks"] = [
        {
            "name": "no_weight_decay_test_accuracy_above_chance",
            "passes": bool(np.mean(te_by_cond["wd_0"]) > 0.10),
            "mean_test_accuracy": float(np.mean(te_by_cond["wd_0"])),
            "chance_level": 0.10,
        },
        {
            "name": "no_weight_decay_test_accuracy_clearly_above_chance_0_20",
            "passes": bool(np.mean(te_by_cond["wd_0"]) > 0.20),
            "mean_test_accuracy": float(np.mean(te_by_cond["wd_0"])),
            "threshold": 0.20,
        },
        {
            "name": "all_runs_early_stopped_before_epoch_ceiling",
            "passes": bool(not any(reached_ceiling_flags)),
            "num_runs": int(len(reached_ceiling_flags)),
            "num_reached_ceiling": int(sum(reached_ceiling_flags)),
        },
        {
            "name": "train_loss_decreased_all_runs",
            "passes": bool(all(loss_decrease_flags)) if len(loss_decrease_flags) > 0 else False,
            "num_checked": int(len(loss_decrease_flags)),
            "num_pass": int(sum(loss_decrease_flags)) if len(loss_decrease_flags) > 0 else 0,
        },
        {
            "name": "baseline_attack_advantage_positive_no_weight_decay",
            "passes": bool(np.mean(adv_by_cond["wd_0"]) > 0.0),
            "mean_advantage_no_weight_decay": float(np.mean(adv_by_cond["wd_0"])),
        },
        {
            "name": "train_acc_higher_than_test_acc_no_weight_decay",
            "passes": bool(np.mean(np.array(tr_by_cond["wd_0"]) - np.array(te_by_cond["wd_0"])) >= 0.0),
            "mean_train_minus_test_gap": float(np.mean(np.array(tr_by_cond["wd_0"]) - np.array(te_by_cond["wd_0"]))),
        },
    ]

    for cond in cond_names:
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

    if np.mean(te_by_cond["wd_0"]) <= 0.20:
        output["warnings"].append(
            "Stap-10 waarschuwing: baseline no-weight-decay model is niet duidelijk boven kansniveau; interpretatie beperkt."
        )

    if output["results"]["post_hoc_tukey_hsd"].get("performed", False) is False and anova_p >= 0.05:
        output["warnings"].append(
            "ANOVA niet significant; er is geen sterk bewijs voor verschillen tussen weight-decay-condities in MIA advantage."
        )

    # Plot
    try:
        fig, ax = plt.subplots(figsize=(9, 5.5))
        data_plot = [adv_by_cond[c] for c in cond_names]
        pos = np.arange(1, len(cond_names) + 1)
        ax.boxplot(data_plot, positions=pos, widths=0.5)

        for i_seed in range(len(seeds)):
            ys = [adv_by_cond[c][i_seed] for c in cond_names]
            ax.plot(pos, ys, marker="o", linewidth=1, alpha=0.45)

        labels = [f"{output['experiment']['weight_decay_conditions'][c]:g}" for c in cond_names]
        ax.set_xticks(pos)
        ax.set_xticklabels(labels)
        ax.axhline(0.0, color="gray", linestyle="--", linewidth=1)
        ax.set_xlabel("Weight decay")
        ax.set_ylabel("Membership inference advantage (TPR - FPR)")
        ax.set_title("Loss-based MIA advantage vs weight decay (CIFAR-10, small-data regime)")
        fig.tight_layout()
        fig.savefig(PLOT_PATH, dpi=150)
        plt.close(fig)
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
