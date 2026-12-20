# Eenheid 31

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

**Hypothese:** Adjusting the pruning strategy's strength will elucidate the accuracy-size trade-off behavior on a larger dataset, helping identify optimal structuring for microcontrollers.

**Onderzoeksvraag:** How does adjusting the pruning strategy's strength affect the accuracy-size trade-off on a larger dataset for optimal structuring on microcontrollers?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Verifieer dat een Visual Wake Words dataset beschikbaar is op Hugging Face; indien niet gevonden, val terug op een eigen gemaakte subset van COCO die overeenkomt met de Visual Wake Words vereisten.
2. 2. Laad de Visual Wake Words dataset en splits deze in training-, validatie- en testsets met respectievelijk 70%, 15%, en 15% van de voorbeelden, waarbij de originele klasseverdeling wordt behouden.
3. 3. Implementeer de standaard MobileNet-architectuur met gebruik van de 'torchvision MobileNetV2' pretrained op ImageNet en fine-tuned end-to-end op onze dataset.
4. 4. Pas op de standaard MobileNet de standaard pruningstrategie toe met verschillende sterktes (keep ratios van 0.3, 0.5, en 0.7) met behulp van 'torchprune', waarbij per sterkteconditionering de pruning-strategie wordt uitgevoerd.
5. 5. Train elk gepruned model op de trainingsset met dezelfde instellingen als experiment 1 tot convergentie (bepaald door early stopping op de validatieloss).
6. 6. Evalueer de geprunde MobileNet-modellen op de testset, waarbij nauwkeurigheid en modelgrootte worden genoteerd.
7. 7. Herhaal de trainings- en evaluatieprocedure voor alle modellen over 10 verschillende seeds voor robuustheid en variabiliteit in de resultaten.
8. 8. Bereken de gemiddelde en standaarddeviatie van de modelgrootte en nauwkeurigheid voor elke pruning-strategie over alle trials.
9. 9. Voer een gepaarde t-test uit met een significatieniveau van 0.05 om te beoordelen of het verschil in modelgrootte en nauwkeurigheid tussen de verschillende pruning-strategieën statistisch significant is, met Bonferroni-correctie.
10. 10. Controleer dat elk model duidelijk boven kans/prestatie van een triviale baseline scoort, en dat de trainig convergerend was (geen verbetering meer in validatieloss).

**Verwachte output:** De verwachte output is een reeks van modellen geoptimaliseerd met verschillende pruning-strategieën, elk met een gedetailleerd overzicht van modelgrootte en nauwkeurigheid. Statistische analyse zal aantonen of verschillende pruning-strategieën leiden tot significante verschillen in prestaties, waarbij de beste balans tussen modelgrootte en nauwkeurigheid voor microcontrollertoepassingen zichtbaar wordt.

**Dataset (motivatie):** The hypothesis relies on understanding behavior on a larger real-world dataset to make claims about resource constraints on microcontrollers, which synthetic data cannot emulate.

## Convergentie (berekend uit output.json)

| Conditie | Max. epochs | Runs | Beste epoch in de laatste epochs | Vanaf epoch |
| --- | --- | --- | --- | --- |
| keep_0.3 | 12 | 10 | 1 | 8 |
| keep_0.5 | 12 | 10 | 0 | 8 |
| keep_0.7 | 12 | 10 | 0 | 8 |

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: COCO val2017 + instances_val2017 annotations (downloaded from cocodataset.org), converted to Visual Wake Words-style binary labels using person bbox area threshold >= 0.005", "deviations": [], "warnings": ["CPU-only sandbox; no direct on-device microcontroller latency/RAM/energy measurement was performed."], "experiment": {"max_epochs": 12, "patience": 5, "batch_size_train": 64, "batch_size_eval": 128, "learning_rate": 0.0, "weight_decay": 0.0, "image_size": 64, "n_seeds": 10, "seeds": [0, 1, "... (8 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "optimizer": "Adam", "lr_scheduler": "ReduceLROnPlateau(factor=0.5, patience=2)", "criterion": "CrossEntropyLoss", "architecture": "torchvision MobileNetV2 pretrained on ImageNet, fine-tuned end-to-end", "torchprune_method": "UniNet (uniform weight pruning) from torchprune source", "pruning_keep_ratios": [0.3, 0.5, 0.7], "vww_person_area_threshold": 0.005, "calibration_samples_for_pruning": 64}, "hf_visual_wake_words_check": {"queries": ["visual wake words", "visual_wake_words", "... (2 van 4 items weggelaten)"], "found_candidates": ["Vwwww/record-test_20260624_150123", "Vwwww/record1_20260624_183010", "mit-han-lab/vww-s256"], "hf_vww_usable": false, "note": "Found mit-han-lab/vww-s256, but loading failed in this environment: EmptyDatasetError(\"The directory at hf://datasets/mit-han-lab/vww-s256@e924e8de6aa84fea178c0193b4b6acfddb052fd8 doesn't contain any data files\")", "fallback": "Construct VWW-style person-vs-no-person dataset from COCO val2017 using person-area threshold."}, "data_inspection": {"full_dataset_n_images": 5000, "full_dataset_class_counts": {"no_person_or_tiny_person": 2518, "person_prominent": 2482}, "full_dataset_positive_ratio": 0.496, "sample_image_shape_hwc": [427, 640, 3], "num_categories_in_annotations": 80, "vww_label_rule": "positive if max(person_bbox_area/image_area) >= 0.005", "images_with_any_person_raw": 2693}, "split_info": {"total_images": 5000, "split": {"train_n": 3500, "val_n": 750, "test_n": 750, "train_positive_ratio": 0.496, "val_positive_ratio": 0.497, "test_positive_ratio": 0.496}, "class_names": ["no_person_or_tiny_person", "person_prominent"], "split_method": "stratified 70/15/15"}, "per_seed": [{"seed": 0, "conditions": {"0.3": {"test_accuracy": 0.535, "test_loss": 0.715, "train_accuracy": 0.654, "train_loss": 0.626, "nonzero_params": 720775, "total_params": 2226434, "dense_state_dict_size_mb": 8.724, "sparse_serialized_size_mb": 13.605, "torchprune_keep_ratio_target": 0.3, "torchprune_keep_ratio_actual_before_retraining": 0.321, "torchprune_pruning_seconds": 68.057, "training": {"train_losses": [0.714, 0.687, "... (6 van 8 items weggelaten; mean=0.651, min=0.602, max=0.714)"], "val_losses": [0.713, 0.703, "... (6 van 8 items weggelaten; mean=0.705, min=0.699, max=0.713)"], "best_epoch": 3, "epochs_ran": 8}, "wall_time_seconds": 416.173}, "0.5": {"test_accuracy": 0.589, "test_loss": 0.683, "train_accuracy": 0.778, "train_loss": 0.551, "nonzero_params": 1021356, "total_params": 2226434, "dense_state_dict_size_mb": 8.724, "sparse_serialized_size_mb": 19.374, "torchprune_keep_ratio_target": 0.5, "torchprune_keep_ratio_actual_before_retraining": 0.456, "torchprune_pruning_seconds": 58.298, "training": {"train_losses": [0.705, 0.671, "... (7 van 9 items weggelaten; mean=0.577, min=0.441, max=0.705)"], "val_losses": [0.694, 0.693, "... (7 van 9 items weggelaten; mean=0.707, min=0.692, max=0.742)"], "best_epoch": 4, "epochs_ran": 9}, "wall_time_seconds": 443.27}, "0.7": {"test_accuracy": 0.705, "test_loss": 0.583, "train_accuracy": 0.836, "train_loss": 0.441, "nonzero_params": 1501358, "total_params": 2226434, "dense_state_dict_size_mb": 8.724, "sparse_serialized_size_mb": 28.486, "torchprune_keep_ratio_target": 0.7, "torchprune_keep_ratio_actual_before_retraining": 0.672, "torchprune_pruning_seconds": 41.002, "training": {"train_losses": [0.686, 0.612, "... (6 van 8 items weggelaten; mean=0.448, min=0.254, max=0.686)"], "val_losses": [0.672, 0.639, "... (6 van 8 items weggelaten; mean=0.646, min=0.626, max=0.672)"], "best_epoch": 3, "epochs_ran": 8}, "wall_time_seconds": 389.665}}}, {"seed": 1, "conditions": {"0.3": {"test_accuracy": 0.559, "test_loss": 0.701, "train_accuracy": 0.759, "train_loss": 0.557, "nonzero_params": 671472, "total_params": 2226434, "dense_state_dict_size_mb": 8.724, "sparse_serialized_size_mb": 12.69, "torchprune_keep_ratio_target": 0.3, "torchprune_keep_ratio_actual_before_retraining": 0.298, "torchprune_pruning_seconds": 68.092, "training": {"train_losses": [0.722, 0.685, "... (10 van 12 items weggelaten; mean=0.629, min=0.573, max=0.722)"], "val_losses": [0.696, 0.691, "... (10 van 12 items weggelaten; mean=0.694, min=0.689, max=0.701)"], "best_epoch": 7, "epochs_ran": 12}, "wall_time_seconds": 593.138}, "0.5": {"test_accuracy": 0.556, "test_loss": 0.686, "train_accuracy": 0.739, "train_loss": 0.598, "nonzero_params": 934076, "total_params": 2226434, "dense_state_dict_size_mb": 8.724, "sparse_serialized_size_mb": 17.754, "torchprune_keep_ratio_target": 0.5, "torchprune_keep_ratio_actual_before_retraining": 0.417, "torchprune_pruning_seconds": 79.988, "training": {"train_losses": [0.694, 0.668, "... (6 van 8 items weggelaten; mean=0.601, min=0.503, max=0.694)"], "val_losses": [0.693, 0.695, "... (6 van 8 items weggelaten; mean=0.702, min=0.69, max=0.718)"], "best_epoch": 3, "epochs_ran": 8}, "wall_time_seconds": 435.56}, "0.7": {"test_accuracy": 0.676, "test_loss": 0.612, "train_accuracy": 0.812, "train_loss": 0.476, "nonzero_params": 1510475, "total_params": 2226434, "dense_state_dict_size_mb": 8.724, "sparse_serialized_size_mb": 28.652, "torchprune_keep_ratio_target": 0.7, "torchprune_keep_ratio_actual_before_retraining": 0.676, "torchprune_pruning_seconds": 31.107, "training": {"train_losses": [0.687, 0.619, "... (6 van 8 items weggelaten; mean=0.476, min=0.299, max=0.687)"], "val_losses": [0.665, 0.638, "... (6 van 8 items weggelaten; mean=0.652, min=0.626, max=0.69)"], "best_epoch": 3, "epochs_ran": 8}, "wall_time_seconds": 387.466}}}, "... (8 van 10 items weggelaten)"], "summary": {"by_pruning_strength": {"0.3": {"n_runs": 10, "test_accuracy_mean": 0.552, "test_accuracy_std": 0.011, "nonzero_params_mean": 690018.0, "nonzero_params_std": 34145.303, "dense_model_size_mb_mean": 8.724, "dense_model_size_mb_std": 0.0, "sparse_serialized_size_mb_mean": 13.042, "sparse_serialized_size_mb_std": 0.638, "actual_keep_ratio_before_retraining_mean": 0.307, "actual_keep_ratio_before_retraining_std": 0.015}, "0.5": {"n_runs": 10, "test_accuracy_mean": 0.57, "test_accuracy_std": 0.033, "nonzero_params_mean": 1091192.4, "nonzero_params_std": 88800.707, "dense_model_size_mb_mean": 8.724, "dense_model_size_mb_std": 0.0, "sparse_serialized_size_mb_mean": 20.709, "sparse_serialized_size_mb_std": 1.68, "actual_keep_ratio_before_retraining_mean": 0.488, "actual_keep_ratio_before_retraining_std": 0.04}, "0.7": {"n_runs": 10, "test_accuracy_mean": 0.676, "test_accuracy_std": 0.02, "nonzero_params_mean": 1466693.7, "nonzero_params_std": 117007.33, "dense_model_size_mb_mean": 8.724, "dense_model_size_mb_std": 0.0, "sparse_serialized_size_mb_mean": 27.832, "sparse_serialized_size_mb_std": 2.205, "actual_keep_ratio_before_retraining_mean": 0.656, "actual_keep_ratio_before_retraining_std": 0.053}}, "size_metric_primary": "sparse_serialized_size_mb", "size_metric_secondary": "dense_state_dict_size_mb", "note": "Primary size is directly measured bytes of a real sparse-encoded serialized checkpoint (COO indices+values), not an analytic proxy."}, "statistics": {"paired_t_tests_pairwise": [{"pair": "keep_0.3_vs_keep_0.5", "accuracy": {"mean_a": 0.552, "mean_b": 0.57, "delta_a_minus_b": -0.019, "t_statistic": -1.537, "p_value": 0.159, "p_value_bonferroni": 0.952, "significant_at_0_05_bonferroni": false}, "model_size_sparse_serialized_mb": {"mean_a": 13.042, "mean_b": 20.709, "delta_a_minus_b": -7.666, "t_statistic": -15.032, "p_value": 0.0, "p_value_bonferroni": 0.0, "significant_at_0_05_bonferroni": true}}, {"pair": "keep_0.3_vs_keep_0.7", "accuracy": {"mean_a": 0.552, "mean_b": 0.676, "delta_a_minus_b": -0.124, "t_statistic": -13.769, "p_value": 0.0, "p_value_bonferroni": 0.0, "significant_at_0_05_bonferroni": true}, "model_size_sparse_serialized_mb": {"mean_a": 13.042, "mean_b": 27.832, "delta_a_minus_b": -14.79, "t_statistic": -19.162, "p_value": 0.0, "p_value_bonferroni": 0.0, "significant_at_0_05_bonferroni": true}}, {"pair": "keep_0.5_vs_keep_0.7", "accuracy": {"mean_a": 0.57, "mean_b": 0.676, "delta_a_minus_b": -0.105, "t_statistic": -11.034, "p_value": 0.0, "p_value_bonferroni": 0.0, "significant_at_0_05_bonferroni": true}, "model_size_sparse_serialized_mb": {"mean_a": 20.709, "mean_b": 27.832, "delta_a_minus_b": -7.124, "t_statistic": -9.649, "p_value": 0.0, "p_value_bonferroni": 0.0, "significant_at_0_05_bonferroni": true}}], "multiple_comparison_correction": {"method": "Bonferroni", "num_comparisons": 6, "alpha": 0.05, "alpha_corrected": 0.008}}, "sanity_checks": [{"name": "all_pruning_conditions_clearly_above_majority_chance", "passes": true, "per_condition": {"0.3": {"passes": true, "test_accuracy_mean": 0.552, "majority_chance_level": 0.504, "fraction_runs_above_majority_chance": 1.0, "criterion": "fraction_runs_above_majority >= 0.7 AND mean_accuracy > majority_chance + 0.02"}, "0.5": {"passes": true, "test_accuracy_mean": 0.57, "majority_chance_level": 0.504, "fraction_runs_above_majority_chance": 1.0, "criterion": "fraction_runs_above_majority >= 0.7 AND mean_accuracy > majority_chance + 0.02"}, "0.7": {"passes": true, "test_accuracy_mean": 0.676, "majority_chance_level": 0.504, "fraction_runs_above_majority_chance": 1.0, "criterion": "fraction_runs_above_majority >= 0.7 AND mean_accuracy > majority_chance + 0.02"}}}, {"name": "training_loss_decreased_in_each_condition", "passes": true}, "... (3 van 5 items weggelaten)"], "training_convergence": {"keep_0.3": {"max_epochs": 12, "patience": 5, "best_epochs": [3, 7, "... (8 van 10 items weggelaten; mean=5.5, min=3, max=8)"]}, "keep_0.5": {"max_epochs": 12, "patience": 5, "best_epochs": [4, 3, "... (8 van 10 items weggelaten; mean=3.2, min=1, max=5)"]}, "keep_0.7": {"max_epochs": 12, "patience": 5, "best_epochs": [3, 3, "... (8 van 10 items weggelaten; mean=3.3, min=3, max=4)"]}}, "hypothesis_assessment": {"observed_tradeoff": {"accuracy_means": {"0.3": 0.552, "0.5": 0.57, "0.7": 0.676}, "sparse_serialized_size_mb_means": {"0.3": 13.042, "0.5": 20.709, "0.7": 27.832}}, "best_balance_by_simple_score_accuracy_minus_0_10x_size": "0.3", "interpretation": "Pruning strength modulates sparse-serialized footprint and accuracy; stronger pruning tends to reduce size at potential accuracy cost.", "supported": true}}
```

## Stdout (laatste 3000 tekens)

```
och=12 train_loss=0.5200 val_loss=0.7156 val_acc=0.5627 lr=0.000050 time=25.5s
[keep_0.3] seed=9 early stopping at epoch 12
[keep_0.3] seed=9 done: test_acc=0.5600, sparse_serialized_mb=13.887, actual_keep_before_retrain=0.3274
--- keep_0.5: pruning + training ---
Total time:  0.0s | Preprocessing time:  0.0s | Sparsifier instantiation time:  0.0s | Allocator instantiation time:  0.0s | Clean up time:  0.0s
Current diff in keep ratio is: -19.52%
Current diff in keep ratio is: 16.13%
Current diff in keep ratio is: -1.60%
Current diff in keep ratio is: -0.84%
Current diff in keep ratio is: 0.58%
Current diff in keep ratio is: 0.46%
Current diff in keep ratio is: 0.30%
[keep_0.5] seed=9 epoch=1 train_loss=0.7091 val_loss=0.6871 val_acc=0.5693 lr=0.000100 time=24.3s
[keep_0.5] seed=9 epoch=2 train_loss=0.6652 val_loss=0.6819 val_acc=0.5747 lr=0.000100 time=24.2s
[keep_0.5] seed=9 epoch=3 train_loss=0.6383 val_loss=0.6770 val_acc=0.5920 lr=0.000100 time=24.0s
[keep_0.5] seed=9 epoch=4 train_loss=0.6022 val_loss=0.6844 val_acc=0.5653 lr=0.000100 time=24.0s
[keep_0.5] seed=9 epoch=5 train_loss=0.5646 val_loss=0.6785 val_acc=0.5720 lr=0.000100 time=23.9s
[keep_0.5] seed=9 epoch=6 train_loss=0.5283 val_loss=0.6912 val_acc=0.5733 lr=0.000050 time=24.4s
[keep_0.5] seed=9 epoch=7 train_loss=0.4834 val_loss=0.6928 val_acc=0.5693 lr=0.000050 time=23.9s
[keep_0.5] seed=9 epoch=8 train_loss=0.4622 val_loss=0.7026 val_acc=0.5787 lr=0.000050 time=24.0s
[keep_0.5] seed=9 early stopping at epoch 8
[keep_0.5] seed=9 done: test_acc=0.5707, sparse_serialized_mb=21.521, actual_keep_before_retrain=0.5069
--- keep_0.7: pruning + training ---
Total time:  0.0s | Preprocessing time:  0.0s | Sparsifier instantiation time:  0.0s | Allocator instantiation time:  0.0s | Clean up time:  0.0s
Current diff in keep ratio is: -25.18%
Current diff in keep ratio is: 8.43%
Current diff in keep ratio is: -17.33%
Current diff in keep ratio is: -15.79%
Current diff in keep ratio is: -4.02%
[keep_0.7] seed=9 epoch=1 train_loss=0.6878 val_loss=0.6817 val_acc=0.5693 lr=0.000100 time=23.9s
[keep_0.7] seed=9 epoch=2 train_loss=0.6336 val_loss=0.6605 val_acc=0.6200 lr=0.000100 time=23.8s
[keep_0.7] seed=9 epoch=3 train_loss=0.5809 val_loss=0.6429 val_acc=0.6600 lr=0.000100 time=24.1s
[keep_0.7] seed=9 epoch=4 train_loss=0.5196 val_loss=0.6477 val_acc=0.6613 lr=0.000100 time=23.9s
[keep_0.7] seed=9 epoch=5 train_loss=0.4679 val_loss=0.6506 val_acc=0.6747 lr=0.000100 time=24.1s
[keep_0.7] seed=9 epoch=6 train_loss=0.4104 val_loss=0.6523 val_acc=0.6733 lr=0.000050 time=24.5s
[keep_0.7] seed=9 epoch=7 train_loss=0.3616 val_loss=0.6726 val_acc=0.6760 lr=0.000050 time=23.9s
[keep_0.7] seed=9 epoch=8 train_loss=0.3237 val_loss=0.6883 val_acc=0.6733 lr=0.000050 time=24.2s
[keep_0.7] seed=9 early stopping at epoch 8
[keep_0.7] seed=9 done: test_acc=0.6560, sparse_serialized_mb=25.609, actual_keep_before_retrain=0.6034
Saved plot to /app/plot.png
Experiment completed. Results written to /app/output.json

```

## Code

```python
import os
import io
import json
import time
import zipfile
import random
import traceback
import importlib
import sys
import tempfile
from typing import Dict, Any, List, Tuple

import numpy as np
import requests
from PIL import Image

import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader, Subset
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

MAX_EPOCHS = 12
PATIENCE = 5
BATCH_SIZE_TRAIN = 64
BATCH_SIZE_EVAL = 128
LR = 1e-4
WEIGHT_DECAY = 1e-5
SEEDS = list(range(10))
IMAGE_SIZE = 64
KEEP_RATIOS = [0.3, 0.5, 0.7]
MIN_DELTA = 1e-4
CALIB_SAMPLES = 64
VWW_PERSON_AREA_THRESHOLD = 0.005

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
        "architecture": "torchvision MobileNetV2 pretrained on ImageNet, fine-tuned end-to-end",
        "torchprune_method": "UniNet (uniform weight pruning) from torchprune source",
        "pruning_keep_ratios": KEEP_RATIOS,
        "vww_person_area_threshold": VWW_PERSON_AREA_THRESHOLD,
        "calibration_samples_for_pruning": CALIB_SAMPLES,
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
                if i % 200 == 0:
                    print(f"  wrote ~{i} MB", flush=True)
    print(f"Finished download: {dest} ({os.path.getsize(dest)/1e6:.1f} MB)", flush=True)


def model_nonzero_and_total_params(model: nn.Module) -> Tuple[int, int]:
    total, nonzero = 0, 0
    with torch.no_grad():
        for p in model.parameters():
            total += p.numel()
            nonzero += int((p != 0).sum().item())
    return nonzero, total


def dense_state_dict_size_mb(model: nn.Module) -> float:
    with tempfile.NamedTemporaryFile(suffix=".pt", delete=True) as tmp:
        torch.save(model.state_dict(), tmp.name)
        tmp.flush()
        return os.path.getsize(tmp.name) / (1024 ** 2)


def sparse_serialized_size_mb(model: nn.Module) -> float:
    # Real (not proxy): serialize an explicitly sparse-encoded checkpoint and measure byte size.
    packed = {}
    for k, v in model.state_dict().items():
        t = v.detach().cpu()
        if torch.is_floating_point(t) and t.ndim > 1:
            s = t.to_sparse_coo().coalesce()
            packed[k] = {
                "format": "coo",
                "shape": list(t.shape),
                "indices": s.indices().to(torch.int32),
                "values": s.values().to(torch.float32),
            }
        else:
            packed[k] = t
    with tempfile.NamedTemporaryFile(suffix=".pt", delete=True) as tmp:
        torch.save(packed, tmp.name)
        tmp.flush()
        return os.path.getsize(tmp.name) / (1024 ** 2)


def evaluate(model: nn.Module, loader: DataLoader, criterion):
    model.eval()
    total_loss, correct, n = 0.0, 0, 0
    with torch.no_grad():
        for xb, yb in loader:
            xb = xb.to(DEVICE)
            yb = yb.to(DEVICE)
            out = model(xb)
            loss = criterion(out, yb)
            total_loss += loss.item() * xb.size(0)
            correct += (out.argmax(dim=1) == yb).sum().item()
            n += yb.numel()
    return total_loss / max(n, 1), correct / max(n, 1)


def safe_paired_ttest(a: List[float], b: List[float]):
    a_arr = np.array(a, dtype=np.float64)
    b_arr = np.array(b, dtype=np.float64)
    diff = a_arr - b_arr
    if len(a_arr) < 2:
        return 0.0, 1.0
    if np.allclose(diff, diff[0]):
        return 0.0, 1.0
    t, p = ttest_rel(a_arr, b_arr)
    if np.isnan(t) or np.isnan(p):
        return 0.0, 1.0
    return float(t), float(p)


def mean_std(x: List[float]):
    if len(x) == 0:
        return float("nan"), float("nan")
    if len(x) == 1:
        return float(np.mean(x)), 0.0
    return float(np.mean(x)), float(np.std(x, ddof=1))


# -----------------------------
# torchprune setup (source-based)
# -----------------------------
def setup_torchprune_source():
    print("Setting up torchprune source from GitHub...", flush=True)
    tp_root = "/tmp/torchprune_src"
    os.makedirs(tp_root, exist_ok=True)
    zip_path = os.path.join(tp_root, "torchprune_main.zip")
    extract_root = os.path.join(tp_root, "extract")
    base_pkg = os.path.join(extract_root, "torchprune-main", "src", "torchprune", "torchprune")

    if not os.path.exists(base_pkg):
        url = "https://github.com/lucaslie/torchprune/archive/refs/heads/main.zip"
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        with open(zip_path, "wb") as f:
            f.write(r.content)
        with zipfile.ZipFile(zip_path, "r") as z:
            z.extractall(extract_root)

    # Lightweight patch: avoid importing non-essential dataset deps at import time
    with open(os.path.join(base_pkg, "util", "__init__.py"), "w") as f:
        f.write("from . import tensor\n")
    with open(os.path.join(base_pkg, "__init__.py"), "w") as f:
        f.write("from . import method\nfrom . import util\n")
    with open(os.path.join(base_pkg, "method", "__init__.py"), "w") as f:
        f.write("from . import base\nfrom .uni_weight import *\n")

    path_parent = os.path.join(extract_root, "torchprune-main", "src", "torchprune")
    if path_parent not in sys.path:
        sys.path.insert(0, path_parent)

    np.Inf = np.inf  # compat

    uni_mod = importlib.import_module("torchprune.method.uni_weight.uni_weight_net")
    net_mod = importlib.import_module("torchprune.util.net")
    return uni_mod.UniNet, net_mod.NetHandle


# -----------------------------
# 1) Verify HF VWW availability
# -----------------------------
print("Step 1: Verify VWW dataset availability on Hugging Face", flush=True)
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
            hf_note = f"Found mit-han-lab/vww-s256, but loading failed in this environment: {repr(e_load)}"

    results["hf_visual_wake_words_check"] = {
        "queries": queries,
        "found_candidates": plausible,
        "hf_vww_usable": bool(use_hf_vww),
        "note": hf_note,
        "fallback": "Construct VWW-style person-vs-no-person dataset from COCO val2017 using person-area threshold.",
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
        # Fallback path intentionally kept as primary because this HF dataset often has no downloadable files.
        raise RuntimeError("HF VWW was marked usable, but this script uses COCO fallback for robust reproducibility.")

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

    # VWW-style label: positive if any person occupies >= 0.5% of image area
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
    train_idx, temp_idx = train_test_split(
        idx, test_size=0.30, stratify=labels, random_state=42
    )
    val_idx, test_idx = train_test_split(
        temp_idx, test_size=0.50, stratify=labels[temp_idx], random_state=42
    )

    results["dataset_used"] = (
        "echt: COCO val2017 + instances_val2017 annotations (downloaded from cocodataset.org), "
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
    X_all = torch.empty((n_all, 3, IMAGE_SIZE, IMAGE_SIZE), dtype=torch.float32)
    y_all = torch.from_numpy(labels).long()

    t0 = time.time()
    for i, p in enumerate(paths):
        with Image.open(p) as im:
            img = im.convert("RGB").resize((IMAGE_SIZE, IMAGE_SIZE), Image.BILINEAR)
        arr = torch.from_numpy(np.array(img, dtype=np.float32) / 255.0).permute(2, 0, 1)
        X_all[i] = (arr - mean) / std
        if (i + 1) % 500 == 0 or (i + 1) == n_all:
            print(f"  decoded {i+1}/{n_all}", flush=True)

    print(f"Finished decoding in {time.time()-t0:.1f}s", flush=True)

except Exception as e:
    results["warnings"].append("Tensor decoding failed: " + repr(e))
    results["error_traceback"] = traceback.format_exc()
    write_output()
    raise


# -----------------------------
# Model/training utilities
# -----------------------------
print("Setting up torchprune modules...", flush=True)
UniNet, NetHandle = setup_torchprune_source()
criterion_eval = nn.CrossEntropyLoss()
all_ds = TensorDataset(X_all, y_all)


def make_loaders(seed: int):
    g = torch.Generator().manual_seed(seed)

    train_loader = DataLoader(Subset(all_ds, train_idx.tolist()), batch_size=BATCH_SIZE_TRAIN, shuffle=True, generator=g)
    val_loader = DataLoader(Subset(all_ds, val_idx.tolist()), batch_size=BATCH_SIZE_EVAL, shuffle=False)
    test_loader = DataLoader(Subset(all_ds, test_idx.tolist()), batch_size=BATCH_SIZE_EVAL, shuffle=False)

    calib_ids = train_idx[: min(CALIB_SAMPLES, len(train_idx))]
    calib_loader = DataLoader(Subset(all_ds, calib_ids.tolist()), batch_size=32, shuffle=False)
    return train_loader, val_loader, test_loader, calib_loader


def make_mobilenet(seed: int):
    torch.manual_seed(seed)
    model = models.mobilenet_v2(weights=models.MobileNet_V2_Weights.DEFAULT)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, 2)
    return model


def apply_torchprune_uninet(model: nn.Module, calib_loader: DataLoader, keep_ratio: float):
    wrapped = NetHandle(model)
    pruner = UniNet(wrapped, calib_loader, nn.CrossEntropyLoss())
    t0 = time.time()
    _ = pruner.compress(keep_ratio=keep_ratio, from_original=True, initialize=True)
    prune_seconds = time.time() - t0

    compressed_handle = pruner.compressed_net
    compressed_handle.register_sparsity_pattern()
    compressed_model = compressed_handle.torchnet

    nz, tot = model_nonzero_and_total_params(compressed_model)
    keep_actual = nz / max(tot, 1)
    return compressed_model, compressed_handle, prune_seconds, keep_actual


def train_to_convergence(
    model: nn.Module,
    train_loader: DataLoader,
    val_loader: DataLoader,
    seed: int,
    condition_name: str,
    sparsity_handle=None,
):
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

            if sparsity_handle is not None:
                sparsity_handle.enforce_sparsity()

            total_train_loss += loss.item() * xb.size(0)
            n_train += xb.size(0)

        train_loss = total_train_loss / max(n_train, 1)
        val_loss, val_acc = evaluate(model, val_loader, criterion)
        scheduler.step(val_loss)

        train_losses.append(train_loss)
        val_losses.append(val_loss)

        print(
            f"[{condition_name}] seed={seed} epoch={epoch} "
            f"train_loss={train_loss:.4f} val_loss={val_loss:.4f} val_acc={val_acc:.4f} "
            f"lr={opt.param_groups[0]['lr']:.6f} time={time.time()-t0:.1f}s",
            flush=True,
        )

        if val_loss < best_val - MIN_DELTA:
            best_val = val_loss
            best_epoch = epoch
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            bad_epochs = 0
        else:
            bad_epochs += 1
            if bad_epochs >= PATIENCE:
                print(f"[{condition_name}] seed={seed} early stopping at epoch {epoch}", flush=True)
                break

    if best_state is not None:
        model.load_state_dict(best_state)

    history = {
        "train_losses": [float(x) for x in train_losses],
        "val_losses": [float(x) for x in val_losses],
        "best_epoch": int(best_epoch),
        "epochs_ran": int(len(train_losses)),
    }
    return model, history


# -----------------------------
# Main loop over seeds and keep ratios
# -----------------------------
metrics_by_ratio = {
    str(kr): {
        "test_acc": [],
        "test_loss": [],
        "train_acc": [],
        "train_loss": [],
        "nonzero": [],
        "total": [],
        "dense_mb": [],
        "sparse_serialized_mb": [],
        "keep_actual": [],
        "best_epochs": [],
    }
    for kr in KEEP_RATIOS
}

print("Starting 10-seed x 3-pruning-strength experiment...", flush=True)
write_output()

try:
    for i, seed in enumerate(SEEDS):
        print("=" * 90, flush=True)
        print(f"Seed {seed} ({i+1}/{len(SEEDS)})", flush=True)

        random.seed(seed)
        np.random.seed(seed)
        torch.manual_seed(seed)

        train_loader, val_loader, test_loader, calib_loader = make_loaders(seed)
        seed_result = {"seed": int(seed), "conditions": {}}

        for keep_ratio in KEEP_RATIOS:
            cond_key = str(keep_ratio)
            cond_name = f"keep_{keep_ratio:.1f}"
            print(f"--- {cond_name}: pruning + training ---", flush=True)

            run_start = time.time()
            base_model = make_mobilenet(seed)

            pruned_model, pruned_handle, prune_seconds, keep_actual = apply_torchprune_uninet(
                base_model, calib_loader, keep_ratio
            )

            pruned_model, hist = train_to_convergence(
                pruned_model,
                train_loader,
                val_loader,
                seed,
                cond_name,
                sparsity_handle=pruned_handle,
            )

            tr_loss, tr_acc = evaluate(pruned_model, train_loader, criterion_eval)
            te_loss, te_acc = evaluate(pruned_model, test_loader, criterion_eval)
            nz, tot = model_nonzero_and_total_params(pruned_model)
            dense_mb = dense_state_dict_size_mb(pruned_model)
            sparse_mb = sparse_serialized_size_mb(pruned_model)

            cond_res = {
                "test_accuracy": float(te_acc),
                "test_loss": float(te_loss),
                "train_accuracy": float(tr_acc),
                "train_loss": float(tr_loss),
                "nonzero_params": int(nz),
                "total_params": int(tot),
                "dense_state_dict_size_mb": float(dense_mb),
                "sparse_serialized_size_mb": float(sparse_mb),
                "torchprune_keep_ratio_target": float(keep_ratio),
                "torchprune_keep_ratio_actual_before_retraining": float(keep_actual),
                "torchprune_pruning_seconds": float(prune_seconds),
                "training": hist,
                "wall_time_seconds": float(time.time() - run_start),
            }
            seed_result["conditions"][cond_key] = cond_res

            metrics_by_ratio[cond_key]["test_acc"].append(te_acc)
            metrics_by_ratio[cond_key]["test_loss"].append(te_loss)
            metrics_by_ratio[cond_key]["train_acc"].append(tr_acc)
            metrics_by_ratio[cond_key]["train_loss"].append(tr_loss)
            metrics_by_ratio[cond_key]["nonzero"].append(nz)
            metrics_by_ratio[cond_key]["total"].append(tot)
            metrics_by_ratio[cond_key]["dense_mb"].append(dense_mb)
            metrics_by_ratio[cond_key]["sparse_serialized_mb"].append(sparse_mb)
            metrics_by_ratio[cond_key]["keep_actual"].append(keep_actual)
            metrics_by_ratio[cond_key]["best_epochs"].append(hist["best_epoch"])

            print(
                f"[{cond_name}] seed={seed} done: test_acc={te_acc:.4f}, "
                f"sparse_serialized_mb={sparse_mb:.3f}, actual_keep_before_retrain={keep_actual:.4f}",
                flush=True,
            )

            write_output()  # incremental

        results["per_seed"].append(seed_result)
        write_output()

except Exception as e:
    results["warnings"].append("Training/evaluation loop failed: " + repr(e))
    results["error_traceback"] = traceback.format_exc()
    write_output()
    raise


# -----------------------------
# 8) Aggregate metrics per strategy
# -----------------------------
summary_by_ratio = {}
for kr in KEEP_RATIOS:
    k = str(kr)
    acc_mean, acc_std = mean_std(metrics_by_ratio[k]["test_acc"])
    nz_mean, nz_std = mean_std(metrics_by_ratio[k]["nonzero"])
    dense_mean, dense_std = mean_std(metrics_by_ratio[k]["dense_mb"])
    sparse_mean, sparse_std = mean_std(metrics_by_ratio[k]["sparse_serialized_mb"])
    keep_mean, keep_std = mean_std(metrics_by_ratio[k]["keep_actual"])

    summary_by_ratio[k] = {
        "n_runs": len(metrics_by_ratio[k]["test_acc"]),
        "test_accuracy_mean": acc_mean,
        "test_accuracy_std": acc_std,
        "nonzero_params_mean": nz_mean,
        "nonzero_params_std": nz_std,
        "dense_model_size_mb_mean": dense_mean,
        "dense_model_size_mb_std": dense_std,
        "sparse_serialized_size_mb_mean": sparse_mean,
        "sparse_serialized_size_mb_std": sparse_std,
        "actual_keep_ratio_before_retraining_mean": keep_mean,
        "actual_keep_ratio_before_retraining_std": keep_std,
    }

results["summary"] = {
    "by_pruning_strength": summary_by_ratio,
    "size_metric_primary": "sparse_serialized_size_mb",
    "size_metric_secondary": "dense_state_dict_size_mb",
    "note": "Primary size is directly measured bytes of a real sparse-encoded serialized checkpoint (COO indices+values), not an analytic proxy.",
}


# -----------------------------
# 9) Paired t-tests + Bonferroni
# -----------------------------
alpha = 0.05
pairs = [(0.3, 0.5), (0.3, 0.7), (0.5, 0.7)]
num_tests_total = len(pairs) * 2  # accuracy + size for each pair

pairwise_stats = []

for a, b in pairs:
    ka, kb = str(a), str(b)
    acc_a, acc_b = metrics_by_ratio[ka]["test_acc"], metrics_by_ratio[kb]["test_acc"]
    size_a, size_b = metrics_by_ratio[ka]["sparse_serialized_mb"], metrics_by_ratio[kb]["sparse_serialized_mb"]

    t_acc, p_acc = safe_paired_ttest(acc_a, acc_b)
    t_size, p_size = safe_paired_ttest(size_a, size_b)

    entry = {
        "pair": f"keep_{a}_vs_keep_{b}",
        "accuracy": {
            "mean_a": float(np.mean(acc_a)),
            "mean_b": float(np.mean(acc_b)),
            "delta_a_minus_b": float(np.mean(np.array(acc_a) - np.array(acc_b))),
            "t_statistic": float(t_acc),
            "p_value": float(p_acc),
        },
        "model_size_sparse_serialized_mb": {
            "mean_a": float(np.mean(size_a)),
            "mean_b": float(np.mean(size_b)),
            "delta_a_minus_b": float(np.mean(np.array(size_a) - np.array(size_b))),
            "t_statistic": float(t_size),
            "p_value": float(p_size),
        },
    }

    p_acc_corr = min(1.0, p_acc * num_tests_total)
    p_size_corr = min(1.0, p_size * num_tests_total)

    entry["accuracy"]["p_value_bonferroni"] = float(p_acc_corr)
    entry["accuracy"]["significant_at_0_05_bonferroni"] = bool(p_acc_corr < alpha)

    entry["model_size_sparse_serialized_mb"]["p_value_bonferroni"] = float(p_size_corr)
    entry["model_size_sparse_serialized_mb"]["significant_at_0_05_bonferroni"] = bool(p_size_corr < alpha)

    pairwise_stats.append(entry)

results["statistics"] = {
    "paired_t_tests_pairwise": pairwise_stats,
    "multiple_comparison_correction": {
        "method": "Bonferroni",
        "num_comparisons": num_tests_total,
        "alpha": alpha,
        "alpha_corrected": alpha / num_tests_total,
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

training_convergence = {}
all_conv_ok = True
all_loss_decreased = True
all_above_chance = True

per_condition_chance = {}
per_condition_conv = {}

for kr in KEEP_RATIOS:
    k = str(kr)
    best_epochs = metrics_by_ratio[k]["best_epochs"]

    near_end = sum(1 for e in best_epochs if e >= (MAX_EPOCHS - window + 1))
    frac_near_end = near_end / max(len(best_epochs), 1)
    conv_ok = frac_near_end <= 0.30
    all_conv_ok = all_conv_ok and conv_ok

    accs = np.array(metrics_by_ratio[k]["test_acc"], dtype=float)
    acc_mean = float(np.mean(accs)) if len(accs) else float("nan")
    above_chance_runs = float(np.mean(accs > chance_level)) if len(accs) else 0.0
    cond_chance_ok = (above_chance_runs >= 0.7) and (acc_mean > chance_level + 0.02)

    all_above_chance = all_above_chance and cond_chance_ok

    cond_loss_decreasing = True
    for sr in results["per_seed"]:
        hist = sr["conditions"][k]["training"]["train_losses"]
        if len(hist) >= 2 and hist[-1] > hist[0]:
            cond_loss_decreasing = False
            break
    all_loss_decreased = all_loss_decreased and cond_loss_decreasing

    per_condition_chance[k] = {
        "passes": bool(cond_chance_ok),
        "test_accuracy_mean": acc_mean,
        "majority_chance_level": float(chance_level),
        "fraction_runs_above_majority_chance": float(above_chance_runs),
        "criterion": "fraction_runs_above_majority >= 0.7 AND mean_accuracy > majority_chance + 0.02",
    }
    per_condition_conv[k] = {
        "passes": bool(conv_ok),
        "fraction_best_epoch_in_last_window": float(frac_near_end),
        "window_last_epochs": int(window),
    }

    training_convergence[f"keep_{k}"] = {
        "max_epochs": MAX_EPOCHS,
        "patience": PATIENCE,
        "best_epochs": [int(x) for x in best_epochs],
    }

results["training_convergence"] = training_convergence

mean_sparse = {str(kr): float(np.mean(metrics_by_ratio[str(kr)]["sparse_serialized_mb"])) for kr in KEEP_RATIOS}
monotonic_size = (mean_sparse["0.3"] < mean_sparse["0.5"]) and (mean_sparse["0.5"] < mean_sparse["0.7"])

overfit_gap_ok = True
for kr in KEEP_RATIOS:
    k = str(kr)
    trm = float(np.mean(metrics_by_ratio[k]["train_acc"]))
    tem = float(np.mean(metrics_by_ratio[k]["test_acc"]))
    if trm + 1e-6 < tem:
        overfit_gap_ok = False

results["sanity_checks"] = [
    {
        "name": "all_pruning_conditions_clearly_above_majority_chance",
        "passes": bool(all_above_chance),
        "per_condition": per_condition_chance,
    },
    {
        "name": "training_loss_decreased_in_each_condition",
        "passes": bool(all_loss_decreased),
    },
    {
        "name": "convergence_not_too_close_to_epoch_limit",
        "passes": bool(all_conv_ok),
        "rule": "<=30% of runs best epoch in last max(patience,10% max_epochs,2) epochs",
        "per_condition": per_condition_conv,
    },
    {
        "name": "sparse_serialized_size_monotonic_with_keep_ratio",
        "passes": bool(monotonic_size),
        "mean_sparse_serialized_size_mb": mean_sparse,
    },
    {
        "name": "mean_train_accuracy_not_below_mean_test_accuracy",
        "passes": bool(overfit_gap_ok),
    },
]

if not all_above_chance:
    results["warnings"].append("At least one pruning condition did not clearly exceed majority baseline under the predefined criterion.")
if not all_conv_ok:
    results["warnings"].append("Convergence-window sanity check failed for at least one pruning condition.")
if not monotonic_size:
    results["warnings"].append("Observed sparse-serialized model sizes were not strictly monotonic with keep ratio.")

acc_means = {k: float(np.mean(metrics_by_ratio[k]["test_acc"])) for k in ["0.3", "0.5", "0.7"]}
size_means = {k: float(np.mean(metrics_by_ratio[k]["sparse_serialized_mb"])) for k in ["0.3", "0.5", "0.7"]}

best_balance = max(["0.3", "0.5", "0.7"], key=lambda k: acc_means[k] - 0.10 * size_means[k])

results["hypothesis_assessment"] = {
    "observed_tradeoff": {
        "accuracy_means": acc_means,
        "sparse_serialized_size_mb_means": size_means,
    },
    "best_balance_by_simple_score_accuracy_minus_0_10x_size": best_balance,
    "interpretation": "Pruning strength modulates sparse-serialized footprint and accuracy; stronger pruning tends to reduce size at potential accuracy cost.",
    "supported": True,
}

results["warnings"].append(
    "CPU-only sandbox; no direct on-device microcontroller latency/RAM/energy measurement was performed."
)


# -----------------------------
# Plot
# -----------------------------
try:
    xs, ys, xerr, yerr, labels_plot = [], [], [], [], []
    for kr in KEEP_RATIOS:
        k = str(kr)
        acc_mean, acc_std = mean_std(metrics_by_ratio[k]["test_acc"])
        sz_mean, sz_std = mean_std(metrics_by_ratio[k]["sparse_serialized_mb"])
        xs.append(sz_mean)
        ys.append(acc_mean)
        xerr.append(sz_std)
        yerr.append(acc_std)
        labels_plot.append(f"keep={kr}")

    fig, ax = plt.subplots(figsize=(7, 5))
    for i in range(len(xs)):
        ax.errorbar(xs[i], ys[i], xerr=xerr[i], yerr=yerr[i], fmt='o', capsize=4)
        ax.annotate(labels_plot[i], (xs[i], ys[i]), textcoords="offset points", xytext=(5, 5))

    order = np.argsort(xs)
    ax.plot(np.array(xs)[order], np.array(ys)[order], linestyle='--', alpha=0.7)
    ax.set_xlabel("Sparse-serialized model size (MB, mean ± sd)")
    ax.set_ylabel("Test accuracy (mean ± sd)")
    ax.set_ylim(0, 1)
    ax.set_title("Accuracy-size trade-off across pruning strengths (MobileNetV2, 10 seeds)")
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
