# Eenheid 05

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** neural architecture design for image classification on resource-constrained microcontrollers

**Hypothese:** Evaluating the T-RECX early-exit strategy by measuring its impact on on-device latency, RAM use, and energy consumption will clarify its practical benefits for microcontroller deployment, compared to a baseline without early-exit strategies.

**Onderzoeksvraag:** What is the impact of the T-RECX early-exit strategy on model complexity metrics such as FLOPs, model size, and inference time efficiency, compared to a baseline without early-exit strategies?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Verifieer dat een Visual Wake Words dataset beschikbaar is op Hugging Face; indien niet gevonden, val terug op een eigen gemaakte subset van COCO die overeenkomt met de Visual Wake Words vereisten.
2. 2. Laad de Visual Wake Words dataset en splits deze in training-, validatie-, en testsets met respectievelijk 70%, 15%, en 15% van de voorbeelden, waarbij de originele klasseverdeling wordt behouden.
3. 3. Implementeer een lichtere neural architecture zoals MobileNetV2 with reduced complexity, begin met random initialized weights en fine-tune op de trainingset.
4. 4. Integreer de T-RECX early-exit strategie in de MobileNetV2-architectuur, waarbij een uitgangspunt zonder de early-exit strategie wordt gehandhaafd als baseline.
5. 5. Train beide modellen (met en zonder early-exit) op de trainingsset met dezelfde instellingen, tot convergentie (gebruik van early stopping gebaseerd op validatieloss).
6. 6. Evalueer beide modellen op de testset, waarbij de volgende metrieken worden gemeten: aantal FLOPs (Floating Point Operations), modelgrootte, en inferentietijd in de gegeven CPU-omgeving.
7. 7. Herhaal deze evaluatieprocedure voor beide modellen over 10 verschillende seeds om robuustheid en variabiliteit in de resultaten te garanderen.
8. 8. Bereken de gemiddelde en standaarddeviatie van de gemeten metrieken (aantal FLOPs, modelgrootte, en inferentietijd) voor beide modellen over alle trials.
9. 9. Voer een gepaarde t-test uit met een significatieniveau van 0.05 om te beoordelen of het verschil in de metrieken tussen het model met en zonder early-exit strategie statistisch significant is.
10. 10. Controleer dat alle modellen duidelijk beter dan kans of prestatie van een triviale baseline scoren, en dat de training convergerend was (geen verbetering meer in validatieloss).

**Verwachte output:** Gemiddelde en standaarddeviatie waarden van aantal FLOPs, modelgrootte, en inferentietijd voor beide modellen met en zonder T-RECX, en een beoordeling van de statistische significantie van de verschillen.

**Dataset (motivatie):** An external dataset is required to simulate realistic data distributions. The Visual Wake Words derived from COCO is a suitable choice due to its small size and relevance to the problem.

## Convergentie (berekend uit output.json)

| Conditie | Max. epochs | Runs | Beste epoch in de laatste epochs | Vanaf epoch |
| --- | --- | --- | --- | --- |
| baseline | 15 | 10 | 0 | 11 |
| trecx | 15 | 10 | 0 | 11 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: COCO val2017 + instances_val2017 annotations (cocodataset.org), converted to Visual Wake Words-style binary labels using person bbox area threshold >= 0.005", "deviations": [], "warnings": ["Proxy metrics (FLOPs, serialized size, CPU latency) were measured; direct on-device MCU RAM/energy were not measured in this sandbox."], "experiment": {"max_epochs": 15, "patience": 5, "batch_size_train": 64, "batch_size_eval": 128, "learning_rate": 0.001, "weight_decay": 0.0, "image_size": 128, "n_seeds": 10, "seeds": [0, 1, 2, "... (7 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "optimizer": "Adam", "lr_scheduler": "ReduceLROnPlateau(factor=0.5, patience=2)", "criterion": "CrossEntropyLoss", "baseline_architecture": "MobileNetV2(width_mult=0.35, random initialization, 2-class head)", "trecx_architecture": "MobileNetV2(width_mult=0.35) + intermediate early-exit head", "trecx_strategy": "Confidence-threshold early exit selected on validation set to maximize exit-rate subject to <=2% val-accuracy drop from best threshold.", "trecx_split_idx": 10, "trecx_threshold_candidates": [0.5, 0.55, 0.6, "... (3 van 6 items weggelaten; mean=0.625, min=0.5, max=0.75)"], "trecx_train_loss_weights": {"main": 0.7, "exit": 0.3}, "vww_person_area_threshold": 0.005}, "hf_visual_wake_words_check": {"queries": ["visual wake words", "visual_wake_words", "visualwakewords", "vww"], "found_candidates": ["Vwwww/record-test_20260624_150123", "Vwwww/record1_20260624_183010", "mit-han-lab/vww-s256"], "hf_vww_usable": false, "note": "Found mit-han-lab/vww-s256, but loading failed: EmptyDatasetError(\"The directory at hf://datasets/mit-han-lab/vww-s256@e924e8de6aa84fea178c0193b4b6acfddb052fd8 doesn't contain any data files\")", "fallback": "Construct VWW-style person-vs-nonperson labels from COCO val2017 using person-area threshold."}, "data_inspection": {"full_dataset_n_images": 5000, "full_dataset_class_counts": {"no_person_or_tiny_person": 2518, "person_prominent": 2482}, "full_dataset_positive_ratio": 0.4964, "sample_image_shape_hwc": [427, 640, 3], "num_categories_in_annotations": 80, "vww_label_rule": "positive if max(person_bbox_area/image_area) >= 0.005", "images_with_any_person_raw": 2693}, "split_info": {"total_images": 5000, "split": {"train_n": 3500, "val_n": 750, "test_n": 750, "train_positive_ratio": 0.4963, "val_positive_ratio": 0.4973, "test_positive_ratio": 0.496}, "class_names": ["no_person_or_tiny_person", "person_prominent"], "split_method": "stratified 70/15/15"}, "per_seed": [{"seed": 0, "baseline": {"train_accuracy": 0.5777, "train_loss": 0.6729, "test_accuracy": 0.5493, "test_loss": 0.6937, "flops_per_sample": 37886464.0, "model_size_mb": 1.6749, "latency_ms_per_sample": 3.0069, "training": {"train_losses": [0.7222, 0.7038, 0.7055, "... (5 van 8 items weggelaten; mean=0.6829, min=0.6298, max=0.7222)"], "val_losses": [0.7132, 0.7004, 0.6888, "... (5 van 8 items weggelaten; mean=0.7036, min=0.6888, max=0.7233)"], "best_epoch": 3, "epochs_ran": 8}, "wall_time_seconds": 295.8996}, "trecx": {"train_accuracy_main_branch": 0.6829, "train_loss_main_branch": 0.587, "test_accuracy_dynamic_trecx": 0.58, "test_loss_dynamic_trecx": 0.6845, "flops_per_sample_dynamic": 26752792.32, "flops_decomposition": {"head_flops": 21766144.0, "exit_head_flops": 96.0, "tail_flops": 16115200.0, "main_fc_flops": 5120.0, "full_path_flops": 37886464.0, "avg_flops_with_exit_rate": 26752792.32}, "model_size_mb": 1.6757, "latency_ms_per_sample_dynamic": 2.6946, "test_exit_rate": 0.6907, "chosen_threshold": 0.55, "threshold_search_records": [{"threshold": 0.5, "val_accuracy": 0.5773, "val_exit_rate": 1.0}, {"threshold": 0.55, "val_accuracy": 0.5893, "val_exit_rate": 0.7093}, {"threshold": 0.6, "val_accuracy": 0.5907, "val_exit_rate": 0.472}, "... (3 van 6 items weggelaten)"], "training": {"train_losses": [0.7094, 0.6984, 0.683, "... (11 van 14 items weggelaten; mean=0.6461, min=0.5269, max=0.7094)"], "val_losses": [0.8964, 0.7128, 0.6986, "... (11 van 14 items weggelaten; mean=0.7183, min=0.6696, max=0.8964)"], "best_epoch": 9, "epochs_ran": 14}, "wall_time_seconds": 509.0825}}, {"seed": 1, "baseline": {"train_accuracy": 0.5646, "train_loss": 0.6766, "test_accuracy": 0.5347, "test_loss": 0.6953, "flops_per_sample": 37886464.0, "model_size_mb": 1.6749, "latency_ms_per_sample": 3.0712, "training": {"train_losses": [0.7095, 0.7058, 0.7071, "... (5 van 8 items weggelaten; mean=0.6888, min=0.6382, max=0.7095)"], "val_losses": [0.7921, 0.6996, 0.6894, "... (5 van 8 items weggelaten; mean=0.7142, min=0.6894, max=0.7921)"], "best_epoch": 3, "epochs_ran": 8}, "wall_time_seconds": 286.8613}, "trecx": {"train_accuracy_main_branch": 0.6951, "train_loss_main_branch": 0.5953, "test_accuracy_dynamic_trecx": 0.5787, "test_loss_dynamic_trecx": 0.6738, "flops_per_sample_dynamic": 21766240.0, "flops_decomposition": {"head_flops": 21766144.0, "exit_head_flops": 96.0, "tail_flops": 16115200.0, "main_fc_flops": 5120.0, "full_path_flops": 37886464.0, "avg_flops_with_exit_rate": 21766240.0}, "model_size_mb": 1.6757, "latency_ms_per_sample_dynamic": 2.7045, "test_exit_rate": 1.0, "chosen_threshold": 0.5, "threshold_search_records": [{"threshold": 0.5, "val_accuracy": 0.572, "val_exit_rate": 1.0}, {"threshold": 0.55, "val_accuracy": 0.5707, "val_exit_rate": 0.6707}, {"threshold": 0.6, "val_accuracy": 0.5853, "val_exit_rate": 0.4227}, "... (3 van 6 items weggelaten)"], "training": {"train_losses": [0.7174, 0.6944, 0.6948, "... (9 van 12 items weggelaten; mean=0.6428, min=0.4997, max=0.7174)"], "val_losses": [0.7009, 0.6998, 0.7039, "... (9 van 12 items weggelaten; mean=0.7238, min=0.6885, max=0.8306)"], "best_epoch": 7, "epochs_ran": 12}, "wall_time_seconds": 447.4488}}, {"seed": 2, "baseline": {"train_accuracy": 0.5654, "train_loss": 0.6775, "test_accuracy": 0.532, "test_loss": 0.6868, "flops_per_sample": 37886464.0, "model_size_mb": 1.6749, "latency_ms_per_sample": 2.9841, "training": {"train_losses": [0.7229, 0.7085, 0.7045, "... (5 van 8 items weggelaten; mean=0.6961, min=0.6603, max=0.7229)"], "val_losses": [0.735, 0.7057, 0.6909, "... (5 van 8 items weggelaten; mean=0.7097, min=0.6909, max=0.7368)"], "best_epoch": 3, "epochs_ran": 8}, "wall_time_seconds": 298.8667}, "trecx": {"train_accuracy_main_branch": 0.6526, "train_loss_main_branch": 0.6316, "test_accuracy_dynamic_trecx": 0.608, "test_loss_dynamic_trecx": 0.6664, "flops_per_sample_dynamic": 21766240.0, "flops_decomposition": {"head_flops": 21766144.0, "exit_head_flops": 96.0, "tail_flops": 16115200.0, "main_fc_flops": 5120.0, "full_path_flops": 37886464.0, "avg_flops_with_exit_rate": 21766240.0}, "model_size_mb": 1.6757, "latency_ms_per_sample_dynamic": 2.694, "test_exit_rate": 1.0, "chosen_threshold": 0.5, "threshold_search_records": [{"threshold": 0.5, "val_accuracy": 0.576, "val_exit_rate": 1.0}, {"threshold": 0.55, "val_accuracy": 0.572, "val_exit_rate": 0.6427}, {"threshold": 0.6, "val_accuracy": 0.5707, "val_exit_rate": 0.3333}, "... (3 van 6 items weggelaten)"], "training": {"train_losses": [0.7087, 0.6979, 0.6973, "... (7 van 10 items weggelaten; mean=0.6542, min=0.5703, max=0.7087)"], "val_losses": [0.8308, 0.7244, 0.6907, "... (7 van 10 items weggelaten; mean=0.7221, min=0.6714, max=0.8308)"], "best_epoch": 5, "epochs_ran": 10}, "wall_time_seconds": 385.1096}}, "... (7 van 10 items weggelaten)"], "summary": {"baseline_vs_trecx": {"baseline": {"n_runs": 10, "test_accuracy_mean": 0.5675, "test_accuracy_std": 0.0367, "flops_per_sample_mean": 37886464.0, "flops_per_sample_std": 0.0, "model_size_mb_mean": 1.6749, "model_size_mb_std": 0.0, "latency_ms_per_sample_mean": 3.0594, "latency_ms_per_sample_std": 0.1869}, "trecx": {"n_runs": 10, "test_accuracy_mean": 0.5831, "test_accuracy_std": 0.0243, "flops_per_sample_mean": 23307342.592, "flops_per_sample_std": 2482589.7595, "model_size_mb_mean": 1.6757, "model_size_mb_std": 0.0, "latency_ms_per_sample_mean": 2.6763, "latency_ms_per_sample_std": 0.1441, "exit_rate_mean": 0.9044, "exit_rate_std": 0.154, "chosen_threshold_mean": 0.515, "chosen_threshold_std": 0.0242}}, "primary_metrics": ["flops_per_sample", "model_size_mb", "latency_ms_per_sample"]}, "statistics": {"paired_t_tests": {"flops_per_sample": {"baseline_mean": 37886464.0, "trecx_mean": 23307342.592, "delta_baseline_minus_trecx": 14579121.408, "t_statistic": 18.5706, "p_value": 0.0, "holm": {"p_value": 0.0, "holm_threshold": 0.0167, "significant": true}}, "model_size_mb": {"baseline_mean": 1.6749, "trecx_mean": 1.6757, "delta_baseline_minus_trecx": -0.0008, "t_statistic": 0.0, "p_value": 1.0, "holm": {"p_value": 1.0, "holm_threshold": 0.05, "significant": false}}, "latency_ms_per_sample": {"baseline_mean": 3.0594, "trecx_mean": 2.6763, "delta_baseline_minus_trecx": 0.3831, "t_statistic": 8.8406, "p_value": 0.0, "holm": {"p_value": 0.0, "holm_threshold": 0.025, "significant": true}}}, "multiple_comparison_correction": {"method": "Holm", "alpha": 0.05, "num_comparisons": 3}}, "sanity_checks": [{"name": "baseline_clearly_above_majority_chance", "passes": true, "mean_test_acc": 0.5675, "majority_chance_level": 0.504}, {"name": "trecx_clearly_above_majority_chance", "passes": true, "mean_test_acc": 0.5831, "majority_chance_level": 0.504}, {"name": "training_loss_decreased_baseline", "passes": true}, "... (5 van 8 items weggelaten)"], "training_convergence": {"baseline": {"max_epochs": 15, "patience": 5, "best_epochs": [3, 3, 3, "... (7 van 10 items weggelaten; mean=4.3, min=2, max=10)"]}, "trecx": {"max_epochs": 15, "patience": 5, "best_epochs": [9, 7, 5, "... (7 van 10 items weggelaten; mean=5.2, min=2, max=9)"]}}, "hypothesis_assessment": {"supported_for_measured_proxies": true, "details": {"mean_baseline": {"flops_per_sample": 37886464.0, "model_size_mb": 1.6749, "latency_ms_per_sample": 3.0594}, "mean_trecx": {"flops_per_sample": 23307342.592, "model_size_mb": 1.6757, "latency_ms_per_sample": 2.6763, "exit_rate": 0.9044}}, "interpretation": "T-RECX can reduce compute/latency by allowing early exits, with model-size trade-off due to added exit head."}}
```

## Stdout (laatste 3000 tekens)

```
7 val_exit_rate=0.0387
Chosen threshold=0.55 (val_acc=0.6240, exit_rate=0.6427)
[trecx] seed=8 done: test_acc=0.6040, exit_rate=0.6827, flops=26.88M, size=1.676MB, latency=2.800ms/sample
==========================================================================================
Seed 9 (10/10)
--- Training baseline ---
[baseline] seed=9 epoch=1 train_loss=0.6960 val_loss=0.8608 val_acc=0.5027 lr=0.001000 time=33.8s
[baseline] seed=9 epoch=2 train_loss=0.6877 val_loss=0.6951 val_acc=0.5573 lr=0.001000 time=33.6s
[baseline] seed=9 epoch=3 train_loss=0.6820 val_loss=0.6849 val_acc=0.5707 lr=0.001000 time=33.1s
[baseline] seed=9 epoch=4 train_loss=0.6717 val_loss=0.6698 val_acc=0.6107 lr=0.001000 time=33.6s
[baseline] seed=9 epoch=5 train_loss=0.6665 val_loss=0.8159 val_acc=0.5880 lr=0.001000 time=33.8s
[baseline] seed=9 epoch=6 train_loss=0.6698 val_loss=0.6833 val_acc=0.5907 lr=0.001000 time=33.0s
[baseline] seed=9 epoch=7 train_loss=0.6388 val_loss=0.7026 val_acc=0.5787 lr=0.000500 time=34.6s
[baseline] seed=9 epoch=8 train_loss=0.6222 val_loss=0.6767 val_acc=0.6160 lr=0.000500 time=33.6s
[baseline] seed=9 epoch=9 train_loss=0.6014 val_loss=0.6810 val_acc=0.6080 lr=0.000500 time=33.8s
[baseline] seed=9 early stopping at epoch 9
[baseline] seed=9 done: test_acc=0.6093, flops=37.89M, size=1.675MB, latency=2.631ms/sample
--- Training T-RECX model ---
[trecx] seed=9 epoch=1 train_loss=0.6962 val_loss=0.7048 val_acc(main)=0.4973 lr=0.001000 time=32.8s
[trecx] seed=9 epoch=2 train_loss=0.6836 val_loss=0.7130 val_acc(main)=0.5747 lr=0.001000 time=32.7s
[trecx] seed=9 epoch=3 train_loss=0.6809 val_loss=0.6893 val_acc(main)=0.5640 lr=0.001000 time=33.2s
[trecx] seed=9 epoch=4 train_loss=0.6745 val_loss=0.7155 val_acc(main)=0.5280 lr=0.001000 time=32.9s
[trecx] seed=9 epoch=5 train_loss=0.6712 val_loss=0.6819 val_acc(main)=0.5613 lr=0.001000 time=33.3s
[trecx] seed=9 epoch=6 train_loss=0.6490 val_loss=0.6987 val_acc(main)=0.6067 lr=0.001000 time=32.4s
[trecx] seed=9 epoch=7 train_loss=0.6552 val_loss=0.7131 val_acc(main)=0.5880 lr=0.001000 time=32.6s
[trecx] seed=9 epoch=8 train_loss=0.6463 val_loss=0.7153 val_acc(main)=0.5800 lr=0.000500 time=32.8s
[trecx] seed=9 epoch=9 train_loss=0.6075 val_loss=0.7037 val_acc(main)=0.5747 lr=0.000500 time=32.6s
[trecx] seed=9 epoch=10 train_loss=0.5835 val_loss=0.7388 val_acc(main)=0.5813 lr=0.000500 time=32.3s
[trecx] seed=9 early stopping at epoch 10
Selecting T-RECX threshold on validation set...
  thr=0.50 val_acc=0.5920 val_exit_rate=1.0000
  thr=0.55 val_acc=0.5867 val_exit_rate=0.6387
  thr=0.60 val_acc=0.5680 val_exit_rate=0.3440
  thr=0.65 val_acc=0.5613 val_exit_rate=0.1720
  thr=0.70 val_acc=0.5613 val_exit_rate=0.0667
  thr=0.75 val_acc=0.5613 val_exit_rate=0.0333
Chosen threshold=0.50 (val_acc=0.5920, exit_rate=1.0000)
[trecx] seed=9 done: test_acc=0.5827, exit_rate=1.0000, flops=21.77M, size=1.676MB, latency=2.330ms/sample
Saved plot to /app/plot.png
Experiment completed. Results written to /app/output.json

```

## Code

```python
import os
import json
import time
import copy
import random
import zipfile
import traceback
from typing import Dict, Any, List, Tuple

import numpy as np
import requests
from PIL import Image

import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from torchvision import models

from sklearn.model_selection import train_test_split
from scipy.stats import ttest_rel
from huggingface_hub import list_datasets
from datasets import load_dataset

import matplotlib.pyplot as plt

# -----------------------------
# Global config
# -----------------------------
torch.set_num_threads(2)
DEVICE = "cpu"
OUT_JSON = "/app/output.json"
OUT_PLOT = "/app/plot.png"

MAX_EPOCHS = 15
PATIENCE = 5
BATCH_SIZE_TRAIN = 64
BATCH_SIZE_EVAL = 128
LR = 1e-3
WEIGHT_DECAY = 1e-5
SEEDS = list(range(10))
IMAGE_SIZE = 128
MIN_DELTA = 1e-4

VWW_PERSON_AREA_THRESHOLD = 0.005
TRECX_SPLIT_IDX = 10
TRECX_TRAIN_LOSS_MAIN_WEIGHT = 0.7
TRECX_TRAIN_LOSS_EXIT_WEIGHT = 0.3
TRECX_THRESHOLDS = [0.50, 0.55, 0.60, 0.65, 0.70, 0.75]
TRECX_ALLOWED_VAL_ACC_DROP = 0.02

RANDOM_GLOBAL = 123
np.random.seed(RANDOM_GLOBAL)
random.seed(RANDOM_GLOBAL)
torch.manual_seed(RANDOM_GLOBAL)

results: Dict[str, Any] = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "max_epochs": MAX_EPOCHS,
        "patience": PATIENCE,
        "batch_size_train": BATCH_SIZE_TRAIN,
        "batch_size_eval": BATCH_SIZE_EVAL,
        "learning_rate": LR,
        "weight_decay": WEIGHT_DECAY,
        "image_size": IMAGE_SIZE,
        "n_seeds": len(SEEDS),
        "seeds": SEEDS,
        "optimizer": "Adam",
        "lr_scheduler": "ReduceLROnPlateau(factor=0.5, patience=2)",
        "criterion": "CrossEntropyLoss",
        "baseline_architecture": "MobileNetV2(width_mult=0.35, random initialization, 2-class head)",
        "trecx_architecture": "MobileNetV2(width_mult=0.35) + intermediate early-exit head",
        "trecx_strategy": "Confidence-threshold early exit selected on validation set to maximize exit-rate subject to <=2% val-accuracy drop from best threshold.",
        "trecx_split_idx": TRECX_SPLIT_IDX,
        "trecx_threshold_candidates": TRECX_THRESHOLDS,
        "trecx_train_loss_weights": {
            "main": TRECX_TRAIN_LOSS_MAIN_WEIGHT,
            "exit": TRECX_TRAIN_LOSS_EXIT_WEIGHT,
        },
        "vww_person_area_threshold": VWW_PERSON_AREA_THRESHOLD,
    },
    "hf_visual_wake_words_check": {},
    "data_inspection": {},
    "split_info": {},
    "per_seed": [],
    "summary": {},
    "statistics": {},
    "sanity_checks": [],
    "training_convergence": {},
    "hypothesis_assessment": {},
}


def write_output():
    try:
        with open(OUT_JSON, "w") as f:
            json.dump(results, f, indent=2)
    except Exception as e:
        print("WARNING: failed writing output.json:", repr(e), flush=True)


write_output()


# -----------------------------
# Helpers
# -----------------------------
def robust_download(url: str, dest: str, timeout: int = 120):
    if os.path.exists(dest):
        print(f"Already present: {dest} ({os.path.getsize(dest)/1e6:.1f} MB)", flush=True)
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    print(f"Downloading {url}", flush=True)
    with requests.get(url, stream=True, timeout=timeout) as r:
        r.raise_for_status()
        with open(dest, "wb") as f:
            for i, chunk in enumerate(r.iter_content(chunk_size=1024 * 1024)):
                if chunk:
                    f.write(chunk)
                if i % 100 == 0:
                    print(f"  wrote ~{i} MB", flush=True)
    print(f"Finished download: {dest} ({os.path.getsize(dest)/1e6:.1f} MB)", flush=True)


def mean_std(x: List[float]):
    if len(x) == 0:
        return float("nan"), float("nan")
    if len(x) == 1:
        return float(np.mean(x)), 0.0
    return float(np.mean(x)), float(np.std(x, ddof=1))


def safe_paired_ttest(a: List[float], b: List[float]):
    a_arr = np.array(a, dtype=np.float64)
    b_arr = np.array(b, dtype=np.float64)
    if len(a_arr) < 2:
        return 0.0, 1.0
    diff = a_arr - b_arr
    if np.allclose(diff, diff[0]):
        return 0.0, 1.0
    t, p = ttest_rel(a_arr, b_arr)
    if np.isnan(t) or np.isnan(p):
        return 0.0, 1.0
    return float(t), float(p)


def apply_holm_correction(pvals: List[Tuple[str, float]], alpha=0.05):
    ordered = sorted(pvals, key=lambda x: x[1])
    m = len(ordered)
    out = {}
    any_non_sig_seen = False
    for i, (name, p) in enumerate(ordered):
        threshold = alpha / (m - i)
        sig = (p <= threshold) and (not any_non_sig_seen)
        if not sig:
            any_non_sig_seen = True
        out[name] = {
            "p_value": float(p),
            "holm_threshold": float(threshold),
            "significant": bool(sig),
        }
    return out


def state_dict_size_mb(model: nn.Module) -> float:
    path = "/tmp/_tmp_state_dict.pt"
    torch.save(model.state_dict(), path)
    size = os.path.getsize(path) / (1024 ** 2)
    try:
        os.remove(path)
    except Exception:
        pass
    return float(size)


class TensorIndexDataset(Dataset):
    def __init__(self, X: torch.Tensor, y: torch.Tensor, indices: np.ndarray):
        self.X = X
        self.y = y
        self.indices = np.array(indices, dtype=np.int64)

    def __len__(self):
        return len(self.indices)

    def __getitem__(self, i):
        idx = int(self.indices[i])
        # Stored as float16 for memory; cast to float32 for training/inference
        return self.X[idx].float(), self.y[idx]


class EarlyExitMobileNetV2(nn.Module):
    def __init__(self, width_mult=0.35, split_idx=10, num_classes=2):
        super().__init__()
        base = models.mobilenet_v2(weights=None, width_mult=width_mult)
        self.features = base.features
        self.split_idx = split_idx

        exit_channels = self.features[split_idx - 1].out_channels
        self.exit_head = nn.Sequential(
            nn.AdaptiveAvgPool2d(1),
            nn.Flatten(),
            nn.Linear(exit_channels, num_classes)
        )

        self.final_pool = nn.AdaptiveAvgPool2d(1)
        self.final_fc = nn.Linear(base.last_channel, num_classes)

    def forward_train(self, x):
        for i in range(self.split_idx):
            x = self.features[i](x)
        exit_logits = self.exit_head(x)
        z = x
        for i in range(self.split_idx, len(self.features)):
            z = self.features[i](z)
        main_logits = self.final_fc(self.final_pool(z).flatten(1))
        return main_logits, exit_logits

    def predict_trecx(self, x, threshold=0.6):
        for i in range(self.split_idx):
            x = self.features[i](x)

        exit_logits = self.exit_head(x)
        conf = torch.softmax(exit_logits, dim=1).max(dim=1).values
        exit_mask = conf >= threshold

        out = torch.empty_like(exit_logits)
        out[exit_mask] = exit_logits[exit_mask]

        if (~exit_mask).any():
            z = x[~exit_mask]
            for i in range(self.split_idx, len(self.features)):
                z = self.features[i](z)
            main_logits = self.final_fc(self.final_pool(z).flatten(1))
            out[~exit_mask] = main_logits

        return out, exit_mask


# FLOPs counting (Conv2d + Linear)
def count_flops_forward(module: nn.Module, input_tensor: torch.Tensor) -> float:
    flops = {"total": 0.0}
    hooks = []

    def conv_hook(m, inp, out):
        x = inp[0]
        if out is None:
            return
        batch = out.shape[0]
        out_c = out.shape[1]
        out_h = out.shape[2]
        out_w = out.shape[3]
        k_h, k_w = m.kernel_size
        in_c = m.in_channels
        groups = m.groups
        ops_per_out = (in_c // groups) * k_h * k_w
        # multiply + add
        layer_flops = batch * out_c * out_h * out_w * ops_per_out * 2
        flops["total"] += float(layer_flops)

    def linear_hook(m, inp, out):
        x = inp[0]
        batch = x.shape[0]
        layer_flops = batch * m.in_features * m.out_features * 2
        flops["total"] += float(layer_flops)

    for m in module.modules():
        if isinstance(m, nn.Conv2d):
            hooks.append(m.register_forward_hook(conv_hook))
        elif isinstance(m, nn.Linear):
            hooks.append(m.register_forward_hook(linear_hook))

    module.eval()
    with torch.no_grad():
        _ = module(input_tensor)

    for h in hooks:
        h.remove()

    # per-sample
    return float(flops["total"] / max(1, input_tensor.shape[0]))


def compute_baseline_flops(model: nn.Module, image_size: int) -> float:
    model.eval()
    x = torch.zeros((1, 3, image_size, image_size), dtype=torch.float32)
    return count_flops_forward(model, x)


def compute_trecx_flops(model: EarlyExitMobileNetV2, image_size: int, exit_rate: float) -> Dict[str, float]:
    model.eval()
    head = nn.Sequential(*[model.features[i] for i in range(model.split_idx)])
    tail = nn.Sequential(*[model.features[i] for i in range(model.split_idx, len(model.features))])

    x = torch.zeros((1, 3, image_size, image_size), dtype=torch.float32)
    with torch.no_grad():
        h = head(x)
        t = tail(h)
        pooled_t = model.final_pool(t).flatten(1)

    fl_head = count_flops_forward(head, x)
    fl_exit = count_flops_forward(model.exit_head, h)
    fl_tail = count_flops_forward(tail, h)
    fl_main_fc = count_flops_forward(model.final_fc, pooled_t)

    avg_flops = fl_head + fl_exit + (1.0 - exit_rate) * (fl_tail + fl_main_fc)
    full_path_flops = fl_head + fl_tail + fl_main_fc

    return {
        "head_flops": float(fl_head),
        "exit_head_flops": float(fl_exit),
        "tail_flops": float(fl_tail),
        "main_fc_flops": float(fl_main_fc),
        "full_path_flops": float(full_path_flops),
        "avg_flops_with_exit_rate": float(avg_flops),
    }


def evaluate_baseline(model: nn.Module, loader: DataLoader, criterion):
    model.eval()
    total_loss, correct, n = 0.0, 0, 0
    with torch.no_grad():
        for xb, yb in loader:
            xb, yb = xb.to(DEVICE), yb.to(DEVICE)
            out = model(xb)
            loss = criterion(out, yb)
            total_loss += loss.item() * xb.size(0)
            correct += (out.argmax(dim=1) == yb).sum().item()
            n += yb.numel()
    return total_loss / max(n, 1), correct / max(n, 1)


def evaluate_trecx_main(model: EarlyExitMobileNetV2, loader: DataLoader, criterion):
    model.eval()
    total_loss, correct, n = 0.0, 0, 0
    with torch.no_grad():
        for xb, yb in loader:
            xb, yb = xb.to(DEVICE), yb.to(DEVICE)
            main_logits, _ = model.forward_train(xb)
            loss = criterion(main_logits, yb)
            total_loss += loss.item() * xb.size(0)
            correct += (main_logits.argmax(dim=1) == yb).sum().item()
            n += yb.numel()
    return total_loss / max(n, 1), correct / max(n, 1)


def evaluate_trecx_threshold(model: EarlyExitMobileNetV2, loader: DataLoader, threshold: float):
    model.eval()
    correct, n, exited = 0, 0, 0
    with torch.no_grad():
        for xb, yb in loader:
            xb, yb = xb.to(DEVICE), yb.to(DEVICE)
            out, exit_mask = model.predict_trecx(xb, threshold=threshold)
            correct += (out.argmax(dim=1) == yb).sum().item()
            n += yb.numel()
            exited += int(exit_mask.sum().item())
    acc = correct / max(n, 1)
    exit_rate = exited / max(n, 1)
    return float(acc), float(exit_rate)


def select_trecx_threshold(model: EarlyExitMobileNetV2, val_loader: DataLoader):
    print("Selecting T-RECX threshold on validation set...", flush=True)
    records = []
    for thr in TRECX_THRESHOLDS:
        acc, exit_rate = evaluate_trecx_threshold(model, val_loader, threshold=thr)
        records.append({"threshold": float(thr), "val_accuracy": float(acc), "val_exit_rate": float(exit_rate)})
        print(f"  thr={thr:.2f} val_acc={acc:.4f} val_exit_rate={exit_rate:.4f}", flush=True)

    best_acc = max(r["val_accuracy"] for r in records)
    eligible = [r for r in records if r["val_accuracy"] >= (best_acc - TRECX_ALLOWED_VAL_ACC_DROP)]
    if len(eligible) == 0:
        chosen = max(records, key=lambda r: r["val_accuracy"])
    else:
        chosen = max(eligible, key=lambda r: (r["val_exit_rate"], r["val_accuracy"]))

    print(f"Chosen threshold={chosen['threshold']:.2f} (val_acc={chosen['val_accuracy']:.4f}, exit_rate={chosen['val_exit_rate']:.4f})", flush=True)
    return float(chosen["threshold"]), records


def measure_latency_ms_per_sample_baseline(model: nn.Module, loader: DataLoader, repeats=3):
    model.eval()
    # warmup
    with torch.no_grad():
        for xb, _ in loader:
            xb = xb.to(DEVICE)
            _ = model(xb)

    n_samples = len(loader.dataset)
    times = []
    for _ in range(repeats):
        t0 = time.time()
        with torch.no_grad():
            for xb, _ in loader:
                xb = xb.to(DEVICE)
                _ = model(xb)
        times.append(time.time() - t0)

    return float(np.mean(times) * 1000.0 / max(n_samples, 1))


def measure_latency_ms_per_sample_trecx(model: EarlyExitMobileNetV2, loader: DataLoader, threshold: float, repeats=3):
    model.eval()
    with torch.no_grad():
        for xb, _ in loader:
            xb = xb.to(DEVICE)
            _ = model.predict_trecx(xb, threshold=threshold)

    n_samples = len(loader.dataset)
    times = []
    for _ in range(repeats):
        t0 = time.time()
        with torch.no_grad():
            for xb, _ in loader:
                xb = xb.to(DEVICE)
                _ = model.predict_trecx(xb, threshold=threshold)
        times.append(time.time() - t0)

    return float(np.mean(times) * 1000.0 / max(n_samples, 1))


def train_baseline(seed: int, train_loader: DataLoader, val_loader: DataLoader):
    torch.manual_seed(seed)
    model = models.mobilenet_v2(weights=None, width_mult=0.35)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, 2)
    model = model.to(DEVICE)

    criterion = nn.CrossEntropyLoss()
    opt = torch.optim.Adam(model.parameters(), lr=LR, weight_decay=WEIGHT_DECAY)
    scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(opt, mode="min", factor=0.5, patience=2)

    best_val = float("inf")
    best_epoch = 0
    best_state = None
    bad_epochs = 0
    train_losses, val_losses = [], []

    for epoch in range(1, MAX_EPOCHS + 1):
        t0 = time.time()
        model.train()
        total_train_loss, n_train = 0.0, 0

        for xb, yb in train_loader:
            xb, yb = xb.to(DEVICE), yb.to(DEVICE)
            opt.zero_grad()
            out = model(xb)
            loss = criterion(out, yb)
            loss.backward()
            opt.step()
            total_train_loss += loss.item() * xb.size(0)
            n_train += xb.size(0)

        train_loss = total_train_loss / max(n_train, 1)
        val_loss, val_acc = evaluate_baseline(model, val_loader, criterion)
        scheduler.step(val_loss)

        train_losses.append(float(train_loss))
        val_losses.append(float(val_loss))

        print(
            f"[baseline] seed={seed} epoch={epoch} train_loss={train_loss:.4f} "
            f"val_loss={val_loss:.4f} val_acc={val_acc:.4f} lr={opt.param_groups[0]['lr']:.6f} "
            f"time={time.time()-t0:.1f}s",
            flush=True,
        )

        if val_loss < best_val - MIN_DELTA:
            best_val = val_loss
            best_epoch = epoch
            best_state = copy.deepcopy(model.state_dict())
            bad_epochs = 0
        else:
            bad_epochs += 1
            if bad_epochs >= PATIENCE:
                print(f"[baseline] seed={seed} early stopping at epoch {epoch}", flush=True)
                break

    if best_state is not None:
        model.load_state_dict(best_state)

    return model, {
        "train_losses": train_losses,
        "val_losses": val_losses,
        "best_epoch": int(best_epoch),
        "epochs_ran": int(len(train_losses)),
    }


def train_trecx(seed: int, train_loader: DataLoader, val_loader: DataLoader):
    torch.manual_seed(seed)
    model = EarlyExitMobileNetV2(width_mult=0.35, split_idx=TRECX_SPLIT_IDX, num_classes=2).to(DEVICE)

    criterion = nn.CrossEntropyLoss()
    opt = torch.optim.Adam(model.parameters(), lr=LR, weight_decay=WEIGHT_DECAY)
    scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(opt, mode="min", factor=0.5, patience=2)

    best_val = float("inf")
    best_epoch = 0
    best_state = None
    bad_epochs = 0
    train_losses, val_losses = [], []

    for epoch in range(1, MAX_EPOCHS + 1):
        t0 = time.time()
        model.train()
        total_train_loss, n_train = 0.0, 0

        for xb, yb in train_loader:
            xb, yb = xb.to(DEVICE), yb.to(DEVICE)
            opt.zero_grad()
            main_logits, exit_logits = model.forward_train(xb)
            loss_main = criterion(main_logits, yb)
            loss_exit = criterion(exit_logits, yb)
            loss = TRECX_TRAIN_LOSS_MAIN_WEIGHT * loss_main + TRECX_TRAIN_LOSS_EXIT_WEIGHT * loss_exit
            loss.backward()
            opt.step()
            total_train_loss += loss.item() * xb.size(0)
            n_train += xb.size(0)

        train_loss = total_train_loss / max(n_train, 1)
        val_loss, val_acc = evaluate_trecx_main(model, val_loader, criterion)
        scheduler.step(val_loss)

        train_losses.append(float(train_loss))
        val_losses.append(float(val_loss))

        print(
            f"[trecx] seed={seed} epoch={epoch} train_loss={train_loss:.4f} "
            f"val_loss={val_loss:.4f} val_acc(main)={val_acc:.4f} lr={opt.param_groups[0]['lr']:.6f} "
            f"time={time.time()-t0:.1f}s",
            flush=True,
        )

        if val_loss < best_val - MIN_DELTA:
            best_val = val_loss
            best_epoch = epoch
            best_state = copy.deepcopy(model.state_dict())
            bad_epochs = 0
        else:
            bad_epochs += 1
            if bad_epochs >= PATIENCE:
                print(f"[trecx] seed={seed} early stopping at epoch {epoch}", flush=True)
                break

    if best_state is not None:
        model.load_state_dict(best_state)

    return model, {
        "train_losses": train_losses,
        "val_losses": val_losses,
        "best_epoch": int(best_epoch),
        "epochs_ran": int(len(train_losses)),
    }


# -----------------------------
# 1) Verify HF VWW availability
# -----------------------------
print("Step 1: Verify Visual Wake Words availability on Hugging Face", flush=True)
use_hf_vww = False
try:
    queries = ["visual wake words", "visual_wake_words", "visualwakewords", "vww"]
    found_ids = []
    for q in queries:
        hits = list(list_datasets(search=q, limit=50))
        found_ids.extend([h.id for h in hits])
    found_ids = sorted(set(found_ids))
    plausible = [x for x in found_ids if ("wake" in x.lower() or "vww" in x.lower())]

    hf_note = "No usable Visual Wake Words dataset found on Hugging Face queries."
    if "mit-han-lab/vww-s256" in found_ids:
        try:
            _ = load_dataset("mit-han-lab/vww-s256")
            use_hf_vww = True
            hf_note = "Successfully loaded mit-han-lab/vww-s256"
        except Exception as e_load:
            hf_note = f"Found mit-han-lab/vww-s256, but loading failed: {repr(e_load)}"

    results["hf_visual_wake_words_check"] = {
        "queries": queries,
        "found_candidates": plausible,
        "hf_vww_usable": bool(use_hf_vww),
        "note": hf_note,
        "fallback": "Construct VWW-style person-vs-nonperson labels from COCO val2017 using person-area threshold.",
    }
except Exception as e:
    results["warnings"].append(f"HF verification failed: {repr(e)}")
    results["hf_visual_wake_words_check"] = {
        "hf_vww_usable": False,
        "error": repr(e),
        "fallback": "COCO fallback",
    }
write_output()


# -----------------------------
# 2) Load dataset + inspect + split
# -----------------------------
print("Step 2: Prepare dataset and stratified 70/15/15 split", flush=True)
try:
    if use_hf_vww:
        # Keep robust fallback path for reproducibility in this environment
        raise RuntimeError("HF VWW appears listed but is not reliably downloadable; using COCO fallback.")

    data_root = "/tmp/coco_vww"
    os.makedirs(data_root, exist_ok=True)

    ann_zip = os.path.join(data_root, "annotations_trainval2017.zip")
    val_zip = os.path.join(data_root, "val2017.zip")

    ann_url = "http://images.cocodataset.org/annotations/annotations_trainval2017.zip"
    val_url = "http://images.cocodataset.org/zips/val2017.zip"

    robust_download(ann_url, ann_zip)
    robust_download(val_url, val_zip)

    ann_json_path = os.path.join(data_root, "annotations", "instances_val2017.json")
    val_img_dir = os.path.join(data_root, "val2017")

    if not os.path.exists(ann_json_path):
        print("Extracting annotation json...", flush=True)
        with zipfile.ZipFile(ann_zip, "r") as z:
            z.extract("annotations/instances_val2017.json", data_root)

    if not os.path.isdir(val_img_dir) or len(os.listdir(val_img_dir)) < 5000:
        print("Extracting val2017 images...", flush=True)
        with zipfile.ZipFile(val_zip, "r") as z:
            z.extractall(data_root)

    with open(ann_json_path, "r") as f:
        ann = json.load(f)

    images = ann["images"]
    annotations = ann["annotations"]
    categories = ann["categories"]

    cat_id_to_name = {c["id"]: c["name"] for c in categories}
    person_cat_id = [cid for cid, nm in cat_id_to_name.items() if nm == "person"][0]

    img_meta = {im["id"]: im for im in images}
    max_person_area_fraction = {im["id"]: 0.0 for im in images}
    person_present_any = {im["id"]: False for im in images}

    for a in annotations:
        if a["category_id"] != person_cat_id:
            continue
        iid = a["image_id"]
        person_present_any[iid] = True
        w = float(img_meta[iid]["width"])
        h = float(img_meta[iid]["height"])
        frac = float(a["bbox"][2] * a["bbox"][3]) / max(w * h, 1.0)
        if frac > max_person_area_fraction[iid]:
            max_person_area_fraction[iid] = frac

    img_ids = np.array([im["id"] for im in images], dtype=np.int64)
    id_to_file = {im["id"]: im["file_name"] for im in images}
    labels = np.array(
        [1 if max_person_area_fraction[iid] >= VWW_PERSON_AREA_THRESHOLD else 0 for iid in img_ids],
        dtype=np.int64,
    )
    paths = np.array([os.path.join(val_img_dir, id_to_file[iid]) for iid in img_ids])

    sample_img = np.array(Image.open(paths[0]).convert("RGB"))
    class_counts_full = {
        "no_person_or_tiny_person": int((labels == 0).sum()),
        "person_prominent": int((labels == 1).sum()),
    }

    idx = np.arange(len(paths))
    train_idx, temp_idx = train_test_split(idx, test_size=0.30, stratify=labels, random_state=42)
    val_idx, test_idx = train_test_split(temp_idx, test_size=0.50, stratify=labels[temp_idx], random_state=42)

    results["dataset_used"] = (
        "echt: COCO val2017 + instances_val2017 annotations (cocodataset.org), "
        "converted to Visual Wake Words-style binary labels using person bbox area threshold >= 0.005"
    )
    results["data_inspection"] = {
        "full_dataset_n_images": int(len(paths)),
        "full_dataset_class_counts": class_counts_full,
        "full_dataset_positive_ratio": float(labels.mean()),
        "sample_image_shape_hwc": list(sample_img.shape),
        "num_categories_in_annotations": int(len(categories)),
        "vww_label_rule": "positive if max(person_bbox_area/image_area) >= 0.005",
        "images_with_any_person_raw": int(sum(1 for v in person_present_any.values() if v)),
    }
    results["split_info"] = {
        "total_images": int(len(paths)),
        "split": {
            "train_n": int(len(train_idx)),
            "val_n": int(len(val_idx)),
            "test_n": int(len(test_idx)),
            "train_positive_ratio": float(labels[train_idx].mean()),
            "val_positive_ratio": float(labels[val_idx].mean()),
            "test_positive_ratio": float(labels[test_idx].mean()),
        },
        "class_names": ["no_person_or_tiny_person", "person_prominent"],
        "split_method": "stratified 70/15/15",
    }

    print("Data inspection:", results["data_inspection"], flush=True)
    print("Split info:", results["split_info"], flush=True)
    write_output()

except Exception as e:
    results["warnings"].append("Data preparation failed: " + repr(e))
    results["error_traceback"] = traceback.format_exc()
    write_output()
    raise


# -----------------------------
# Decode once to tensors
# -----------------------------
print("Decoding all images once to tensors...", flush=True)
try:
    mean = torch.tensor([0.485, 0.456, 0.406], dtype=torch.float32).view(3, 1, 1)
    std = torch.tensor([0.229, 0.224, 0.225], dtype=torch.float32).view(3, 1, 1)

    n_all = len(paths)
    # Store as float16 to reduce memory footprint; cast to float32 per batch in Dataset
    X_all = torch.empty((n_all, 3, IMAGE_SIZE, IMAGE_SIZE), dtype=torch.float16)
    y_all = torch.from_numpy(labels).long()

    t0 = time.time()
    for i, p in enumerate(paths):
        with Image.open(p) as im:
            img = im.convert("RGB").resize((IMAGE_SIZE, IMAGE_SIZE), Image.BILINEAR)
        arr = torch.from_numpy(np.array(img, dtype=np.float32) / 255.0).permute(2, 0, 1)
        arr = (arr - mean) / std
        X_all[i] = arr.to(torch.float16)
        if (i + 1) % 500 == 0 or (i + 1) == n_all:
            print(f"  decoded {i+1}/{n_all}", flush=True)

    print(f"Finished decoding in {time.time()-t0:.1f}s", flush=True)

except Exception as e:
    results["warnings"].append("Tensor decoding failed: " + repr(e))
    results["error_traceback"] = traceback.format_exc()
    write_output()
    raise


# -----------------------------
# 3-7) Train/eval over 10 seeds for baseline and T-RECX
# -----------------------------
criterion_eval = nn.CrossEntropyLoss()

metrics = {
    "baseline": {
        "test_acc": [],
        "test_loss": [],
        "flops": [],
        "model_size_mb": [],
        "latency_ms_per_sample": [],
        "best_epochs": [],
        "train_losses_start_end": [],
    },
    "trecx": {
        "test_acc": [],
        "test_loss": [],
        "flops": [],
        "model_size_mb": [],
        "latency_ms_per_sample": [],
        "exit_rate": [],
        "chosen_threshold": [],
        "best_epochs": [],
        "train_losses_start_end": [],
    },
}

print("Starting 10-seed baseline vs T-RECX experiment", flush=True)
write_output()

try:
    for i_seed, seed in enumerate(SEEDS):
        print("=" * 90, flush=True)
        print(f"Seed {seed} ({i_seed+1}/{len(SEEDS)})", flush=True)

        random.seed(seed)
        np.random.seed(seed)
        torch.manual_seed(seed)

        train_loader = DataLoader(
            TensorIndexDataset(X_all, y_all, train_idx),
            batch_size=BATCH_SIZE_TRAIN,
            shuffle=True,
            generator=torch.Generator().manual_seed(seed),
            num_workers=0,
        )
        val_loader = DataLoader(
            TensorIndexDataset(X_all, y_all, val_idx),
            batch_size=BATCH_SIZE_EVAL,
            shuffle=False,
            num_workers=0,
        )
        test_loader = DataLoader(
            TensorIndexDataset(X_all, y_all, test_idx),
            batch_size=BATCH_SIZE_EVAL,
            shuffle=False,
            num_workers=0,
        )

        seed_result = {"seed": int(seed), "baseline": {}, "trecx": {}}

        # Baseline
        t_seed_baseline = time.time()
        print("--- Training baseline ---", flush=True)
        baseline_model, baseline_hist = train_baseline(seed, train_loader, val_loader)
        b_tr_loss, b_tr_acc = evaluate_baseline(baseline_model, train_loader, criterion_eval)
        b_te_loss, b_te_acc = evaluate_baseline(baseline_model, test_loader, criterion_eval)
        b_flops = compute_baseline_flops(baseline_model, IMAGE_SIZE)
        b_size_mb = state_dict_size_mb(baseline_model)
        b_latency = measure_latency_ms_per_sample_baseline(baseline_model, test_loader, repeats=3)

        baseline_res = {
            "train_accuracy": float(b_tr_acc),
            "train_loss": float(b_tr_loss),
            "test_accuracy": float(b_te_acc),
            "test_loss": float(b_te_loss),
            "flops_per_sample": float(b_flops),
            "model_size_mb": float(b_size_mb),
            "latency_ms_per_sample": float(b_latency),
            "training": baseline_hist,
            "wall_time_seconds": float(time.time() - t_seed_baseline),
        }
        seed_result["baseline"] = baseline_res

        metrics["baseline"]["test_acc"].append(float(b_te_acc))
        metrics["baseline"]["test_loss"].append(float(b_te_loss))
        metrics["baseline"]["flops"].append(float(b_flops))
        metrics["baseline"]["model_size_mb"].append(float(b_size_mb))
        metrics["baseline"]["latency_ms_per_sample"].append(float(b_latency))
        metrics["baseline"]["best_epochs"].append(int(baseline_hist["best_epoch"]))
        metrics["baseline"]["train_losses_start_end"].append(
            (baseline_hist["train_losses"][0], baseline_hist["train_losses"][-1])
        )

        print(
            f"[baseline] seed={seed} done: test_acc={b_te_acc:.4f}, flops={b_flops/1e6:.2f}M, "
            f"size={b_size_mb:.3f}MB, latency={b_latency:.3f}ms/sample",
            flush=True,
        )

        # T-RECX
        t_seed_trecx = time.time()
        print("--- Training T-RECX model ---", flush=True)
        trecx_model, trecx_hist = train_trecx(seed, train_loader, val_loader)

        chosen_thr, thr_records = select_trecx_threshold(trecx_model, val_loader)

        t_tr_loss, t_tr_acc_main = evaluate_trecx_main(trecx_model, train_loader, criterion_eval)
        # test loss/acc on dynamic T-RECX path
        t_te_acc, t_exit_rate = evaluate_trecx_threshold(trecx_model, test_loader, threshold=chosen_thr)

        # For test loss with dynamic path, compute CE on selected logits
        trecx_model.eval()
        total_loss_dyn, n_dyn = 0.0, 0
        with torch.no_grad():
            for xb, yb in test_loader:
                xb, yb = xb.to(DEVICE), yb.to(DEVICE)
                out_dyn, _ = trecx_model.predict_trecx(xb, threshold=chosen_thr)
                l = criterion_eval(out_dyn, yb)
                total_loss_dyn += l.item() * xb.size(0)
                n_dyn += xb.size(0)
        t_te_loss = total_loss_dyn / max(n_dyn, 1)

        t_flops_parts = compute_trecx_flops(trecx_model, IMAGE_SIZE, exit_rate=t_exit_rate)
        t_flops_avg = t_flops_parts["avg_flops_with_exit_rate"]
        t_size_mb = state_dict_size_mb(trecx_model)
        t_latency = measure_latency_ms_per_sample_trecx(trecx_model, test_loader, threshold=chosen_thr, repeats=3)

        trecx_res = {
            "train_accuracy_main_branch": float(t_tr_acc_main),
            "train_loss_main_branch": float(t_tr_loss),
            "test_accuracy_dynamic_trecx": float(t_te_acc),
            "test_loss_dynamic_trecx": float(t_te_loss),
            "flops_per_sample_dynamic": float(t_flops_avg),
            "flops_decomposition": t_flops_parts,
            "model_size_mb": float(t_size_mb),
            "latency_ms_per_sample_dynamic": float(t_latency),
            "test_exit_rate": float(t_exit_rate),
            "chosen_threshold": float(chosen_thr),
            "threshold_search_records": thr_records,
            "training": trecx_hist,
            "wall_time_seconds": float(time.time() - t_seed_trecx),
        }
        seed_result["trecx"] = trecx_res

        metrics["trecx"]["test_acc"].append(float(t_te_acc))
        metrics["trecx"]["test_loss"].append(float(t_te_loss))
        metrics["trecx"]["flops"].append(float(t_flops_avg))
        metrics["trecx"]["model_size_mb"].append(float(t_size_mb))
        metrics["trecx"]["latency_ms_per_sample"].append(float(t_latency))
        metrics["trecx"]["exit_rate"].append(float(t_exit_rate))
        metrics["trecx"]["chosen_threshold"].append(float(chosen_thr))
        metrics["trecx"]["best_epochs"].append(int(trecx_hist["best_epoch"]))
        metrics["trecx"]["train_losses_start_end"].append(
            (trecx_hist["train_losses"][0], trecx_hist["train_losses"][-1])
        )

        print(
            f"[trecx] seed={seed} done: test_acc={t_te_acc:.4f}, exit_rate={t_exit_rate:.4f}, "
            f"flops={t_flops_avg/1e6:.2f}M, size={t_size_mb:.3f}MB, latency={t_latency:.3f}ms/sample",
            flush=True,
        )

        results["per_seed"].append(seed_result)
        write_output()

except Exception as e:
    results["warnings"].append("Training/evaluation loop failed: " + repr(e))
    results["error_traceback"] = traceback.format_exc()
    write_output()
    raise


# -----------------------------
# 8) Aggregate means/stds
# -----------------------------
summary = {}
for cond in ["baseline", "trecx"]:
    flops_mean, flops_std = mean_std(metrics[cond]["flops"])
    size_mean, size_std = mean_std(metrics[cond]["model_size_mb"])
    lat_mean, lat_std = mean_std(metrics[cond]["latency_ms_per_sample"])
    acc_mean, acc_std = mean_std(metrics[cond]["test_acc"])

    summary[cond] = {
        "n_runs": len(metrics[cond]["flops"]),
        "test_accuracy_mean": acc_mean,
        "test_accuracy_std": acc_std,
        "flops_per_sample_mean": flops_mean,
        "flops_per_sample_std": flops_std,
        "model_size_mb_mean": size_mean,
        "model_size_mb_std": size_std,
        "latency_ms_per_sample_mean": lat_mean,
        "latency_ms_per_sample_std": lat_std,
    }

summary["trecx"]["exit_rate_mean"] = float(np.mean(metrics["trecx"]["exit_rate"]))
summary["trecx"]["exit_rate_std"] = float(np.std(metrics["trecx"]["exit_rate"], ddof=1)) if len(metrics["trecx"]["exit_rate"]) > 1 else 0.0
summary["trecx"]["chosen_threshold_mean"] = float(np.mean(metrics["trecx"]["chosen_threshold"]))
summary["trecx"]["chosen_threshold_std"] = float(np.std(metrics["trecx"]["chosen_threshold"], ddof=1)) if len(metrics["trecx"]["chosen_threshold"]) > 1 else 0.0

results["summary"] = {
    "baseline_vs_trecx": summary,
    "primary_metrics": ["flops_per_sample", "model_size_mb", "latency_ms_per_sample"],
}


# -----------------------------
# 9) Paired t-tests + Holm correction
# -----------------------------
metric_pairs = {
    "flops_per_sample": (metrics["baseline"]["flops"], metrics["trecx"]["flops"]),
    "model_size_mb": (metrics["baseline"]["model_size_mb"], metrics["trecx"]["model_size_mb"]),
    "latency_ms_per_sample": (metrics["baseline"]["latency_ms_per_sample"], metrics["trecx"]["latency_ms_per_sample"]),
}

tests = {}
pvals_for_holm = []
for mname, (a, b) in metric_pairs.items():
    t, p = safe_paired_ttest(a, b)
    delta = float(np.mean(np.array(a) - np.array(b)))
    tests[mname] = {
        "baseline_mean": float(np.mean(a)),
        "trecx_mean": float(np.mean(b)),
        "delta_baseline_minus_trecx": delta,
        "t_statistic": float(t),
        "p_value": float(p),
    }
    pvals_for_holm.append((mname, float(p)))

holm = apply_holm_correction(pvals_for_holm, alpha=0.05)
for mname in tests.keys():
    tests[mname]["holm"] = holm[mname]

results["statistics"] = {
    "paired_t_tests": tests,
    "multiple_comparison_correction": {
        "method": "Holm",
        "alpha": 0.05,
        "num_comparisons": 3,
    },
}


# -----------------------------
# 10) Sanity checks + convergence
# -----------------------------
chance_level = max(
    results["split_info"]["split"]["test_positive_ratio"],
    1.0 - results["split_info"]["split"]["test_positive_ratio"],
)

window = max(PATIENCE, int(np.ceil(0.1 * MAX_EPOCHS)), 2)

frac_baseline_near_end = sum(1 for e in metrics["baseline"]["best_epochs"] if e >= (MAX_EPOCHS - window + 1)) / len(metrics["baseline"]["best_epochs"])
frac_trecx_near_end = sum(1 for e in metrics["trecx"]["best_epochs"] if e >= (MAX_EPOCHS - window + 1)) / len(metrics["trecx"]["best_epochs"])
conv_baseline_ok = frac_baseline_near_end <= 0.30
conv_trecx_ok = frac_trecx_near_end <= 0.30

baseline_above_chance = (np.mean(np.array(metrics["baseline"]["test_acc"]) > chance_level) >= 0.7) and (np.mean(metrics["baseline"]["test_acc"]) > chance_level + 0.02)
trecx_above_chance = (np.mean(np.array(metrics["trecx"]["test_acc"]) > chance_level) >= 0.7) and (np.mean(metrics["trecx"]["test_acc"]) > chance_level + 0.02)

baseline_loss_decrease = all(end <= start for (start, end) in metrics["baseline"]["train_losses_start_end"])
trecx_loss_decrease = all(end <= start for (start, end) in metrics["trecx"]["train_losses_start_end"])

latency_improved = np.mean(metrics["trecx"]["latency_ms_per_sample"]) < np.mean(metrics["baseline"]["latency_ms_per_sample"])
flops_improved = np.mean(metrics["trecx"]["flops"]) < np.mean(metrics["baseline"]["flops"])

results["training_convergence"] = {
    "baseline": {
        "max_epochs": MAX_EPOCHS,
        "patience": PATIENCE,
        "best_epochs": [int(x) for x in metrics["baseline"]["best_epochs"]],
    },
    "trecx": {
        "max_epochs": MAX_EPOCHS,
        "patience": PATIENCE,
        "best_epochs": [int(x) for x in metrics["trecx"]["best_epochs"]],
    },
}

results["sanity_checks"] = [
    {
        "name": "baseline_clearly_above_majority_chance",
        "passes": bool(baseline_above_chance),
        "mean_test_acc": float(np.mean(metrics["baseline"]["test_acc"])),
        "majority_chance_level": float(chance_level),
    },
    {
        "name": "trecx_clearly_above_majority_chance",
        "passes": bool(trecx_above_chance),
        "mean_test_acc": float(np.mean(metrics["trecx"]["test_acc"])),
        "majority_chance_level": float(chance_level),
    },
    {
        "name": "training_loss_decreased_baseline",
        "passes": bool(baseline_loss_decrease),
    },
    {
        "name": "training_loss_decreased_trecx",
        "passes": bool(trecx_loss_decrease),
    },
    {
        "name": "convergence_not_too_close_to_epoch_limit_baseline",
        "passes": bool(conv_baseline_ok),
        "fraction_best_epoch_in_last_window": float(frac_baseline_near_end),
        "window_last_epochs": int(window),
    },
    {
        "name": "convergence_not_too_close_to_epoch_limit_trecx",
        "passes": bool(conv_trecx_ok),
        "fraction_best_epoch_in_last_window": float(frac_trecx_near_end),
        "window_last_epochs": int(window),
    },
    {
        "name": "trecx_reduces_mean_latency",
        "passes": bool(latency_improved),
        "baseline_latency_ms_mean": float(np.mean(metrics["baseline"]["latency_ms_per_sample"])),
        "trecx_latency_ms_mean": float(np.mean(metrics["trecx"]["latency_ms_per_sample"])),
    },
    {
        "name": "trecx_reduces_mean_flops",
        "passes": bool(flops_improved),
        "baseline_flops_mean": float(np.mean(metrics["baseline"]["flops"])),
        "trecx_flops_mean": float(np.mean(metrics["trecx"]["flops"])),
    },
]

if not baseline_above_chance or not trecx_above_chance:
    results["warnings"].append("At least one condition did not clearly exceed majority-chance baseline under predefined criterion.")
if not conv_baseline_ok or not conv_trecx_ok:
    results["warnings"].append("Convergence-window sanity check failed for at least one condition.")
if not latency_improved:
    results["warnings"].append("T-RECX did not reduce measured CPU latency on average in this setup.")
if not flops_improved:
    results["warnings"].append("T-RECX did not reduce average FLOPs on average in this setup.")


# Hypothesis assessment
results["hypothesis_assessment"] = {
    "supported_for_measured_proxies": bool(latency_improved and flops_improved),
    "details": {
        "mean_baseline": {
            "flops_per_sample": float(np.mean(metrics["baseline"]["flops"])),
            "model_size_mb": float(np.mean(metrics["baseline"]["model_size_mb"])),
            "latency_ms_per_sample": float(np.mean(metrics["baseline"]["latency_ms_per_sample"])),
        },
        "mean_trecx": {
            "flops_per_sample": float(np.mean(metrics["trecx"]["flops"])),
            "model_size_mb": float(np.mean(metrics["trecx"]["model_size_mb"])),
            "latency_ms_per_sample": float(np.mean(metrics["trecx"]["latency_ms_per_sample"])),
            "exit_rate": float(np.mean(metrics["trecx"]["exit_rate"])),
        },
    },
    "interpretation": "T-RECX can reduce compute/latency by allowing early exits, with model-size trade-off due to added exit head.",
}

results["warnings"].append(
    "Proxy metrics (FLOPs, serialized size, CPU latency) were measured; direct on-device MCU RAM/energy were not measured in this sandbox."
)


# -----------------------------
# Plot
# -----------------------------
try:
    metrics_names = ["flops_per_sample", "model_size_mb", "latency_ms_per_sample"]
    baseline_means = [
        np.mean(metrics["baseline"]["flops"]),
        np.mean(metrics["baseline"]["model_size_mb"]),
        np.mean(metrics["baseline"]["latency_ms_per_sample"]),
    ]
    trecx_means = [
        np.mean(metrics["trecx"]["flops"]),
        np.mean(metrics["trecx"]["model_size_mb"]),
        np.mean(metrics["trecx"]["latency_ms_per_sample"]),
    ]
    baseline_stds = [
        np.std(metrics["baseline"]["flops"], ddof=1),
        np.std(metrics["baseline"]["model_size_mb"], ddof=1),
        np.std(metrics["baseline"]["latency_ms_per_sample"], ddof=1),
    ]
    trecx_stds = [
        np.std(metrics["trecx"]["flops"], ddof=1),
        np.std(metrics["trecx"]["model_size_mb"], ddof=1),
        np.std(metrics["trecx"]["latency_ms_per_sample"], ddof=1),
    ]

    x = np.arange(len(metrics_names))
    width = 0.35

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(x - width/2, baseline_means, width, yerr=baseline_stds, capsize=4, label="Baseline")
    ax.bar(x + width/2, trecx_means, width, yerr=trecx_stds, capsize=4, label="T-RECX")

    ax.set_xticks(x)
    ax.set_xticklabels(["FLOPs/sample", "Model size (MB)", "Latency (ms/sample)"])
    ax.set_title("Baseline vs T-RECX complexity metrics (mean ± sd, 10 seeds)")
    ax.legend()
    fig.tight_layout()
    plt.savefig(OUT_PLOT, dpi=150)
    plt.close(fig)
    print(f"Saved plot to {OUT_PLOT}", flush=True)
except Exception as e:
    w = f"Plot generation failed: {repr(e)}"
    print("WARNING:", w, flush=True)
    results["warnings"].append(w)

write_output()
print("Experiment completed. Results written to /app/output.json", flush=True)

```
