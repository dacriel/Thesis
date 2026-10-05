"""
Eenmalig hulpscript: haalt echte experiment-specs uit eerdere pipeline-runs en
bewaart ze als vaste testcases in execution/testbench/specs/. Zo kan de
testbank (run_testbench.py) elk van deze gevallen in minuten opnieuw draaien,
zonder literatuur/ontwerp/thesis/grading.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)

DA = "Data_augmentation_strategies_for_improving_neural_network_generalization_on_image_classification_with_limited_training_data"


def stage_path(run_file: str, stage: str) -> str:
    d = json.load(open(run_file, encoding="utf-8"))
    return d["stages"][stage]["path"].replace("\\", "/")


KWS = "pipeline_runs/neural_architecture_design_for_keyword_spotting_on_battery-powered_microcontrollers_20260922_205218.json"
IMG = "pipeline_runs/neural_architecture_design_for_image_classification_on_resource-constrained_microcontrollers_20260922_202307.json"
OBJ = "pipeline_runs/neural_architecture_design_for_low-latency_object_detection_on_edge_GPUs_20260922_203227.json"

CASES = {
    "data_aug_h1_traditional": f"execution/output/{DA}_20260927_221155.json",   # dataset-download-timeout
    "data_aug_h2_gan": f"execution/output/{DA}_20260927_230556.json",            # GAN, nooit uitgevoerd
    "kws_h1_int8_quantization": stage_path(KWS, "experiment_1_execution"),
    "kws_h2_transfer_learning": stage_path(KWS, "experiment_2_execution"),
    "imgcls_h2_quantization": stage_path(IMG, "experiment_2_execution"),
    "objdet_elastic_kernels": stage_path(OBJ, "experiment_1_execution"),
}

out_dir = os.path.join("execution", "testbench", "specs")
os.makedirs(out_dir, exist_ok=True)
for name, path in CASES.items():
    spec = json.load(open(path, encoding="utf-8"))["spec"]
    with open(os.path.join(out_dir, f"{name}.json"), "w", encoding="utf-8") as f:
        json.dump(spec, f, ensure_ascii=False, indent=2)
    print(f"{name:28s} <- {os.path.basename(path)} | externe dataset: {spec.get('requires_external_dataset')}")
