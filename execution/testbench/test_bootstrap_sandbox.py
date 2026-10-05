"""Echte sandbox-test van de pip-bootstrap en auto-imports (Docker nodig, geen API).
Draaien: python execution/testbench/test_bootstrap_sandbox.py"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, "execution"))
sys.path.insert(0, ROOT)
import execute_experiment as ee
from sandbox_runner import run_in_sandbox  # noqa: E402

# A: model vergat `import subprocess`/`json` en importeert VOOR het installeren; tqdm is geen preinstalled
CODE_A = '''import numpy as np
from tqdm import tqdm
subprocess.run(["echo", "subprocess zonder import werkt"])
for _ in tqdm(range(3)):
    pass
open("/app/output.json", "w").write(json.dumps({"ok": True, "np": float(np.zeros(2).sum())}))
'''
# B: package dat niet bestaat -> verwacht duidelijke waarschuwing, daarna een gewone ModuleNotFoundError
CODE_B = '''import prototypenas_does_not_exist_xyz
'''

# C: zwaar framework -> NIET installeren, snelle duidelijke waarschuwing + ModuleNotFoundError (geen timeout)
CODE_C = """import tensorflow as tf
"""
# D: extra torch-ecosysteempackage mag de voorgeinstalleerde torch NIET vervangen
CODE_D = """import torch, json
import torchaudio
open("/app/output.json", "w").write(json.dumps({"torch": torch.__version__}))
"""

for name, code, want_success in [("A (auto-import + bootstrap)", CODE_A, True), ("B (niet-bestaand package)", CODE_B, False),
                                 ("C (tensorflow overgeslagen)", CODE_C, False), ("D (torchaudio, torch vastgepind)", CODE_D, None)]:
    prepared, fixes, offset, err = ee.prepare_code(code)
    print(f"\n=== {name}: voorbereiding = {fixes}")
    r = ee.collect_result(run_in_sandbox(prepared, allow_network=True), prepared)
    ok = True if want_success is None else r["success"] == want_success
    print(f"success={r['success']} (verwacht {want_success}) -> {'OK' if ok else 'FAIL'}")
    tail = (r["stdout"] or "").strip().splitlines()[-3:]
    print("stdout-staart:", tail)
    if not r["success"]:
        print("stderr-staart:", (r["stderr"] or "").strip().splitlines()[-2:])
    if name.startswith("D"):
        print("output:", r.get("output"), "(verwacht 2.14.0+cpu, de voorgeinstalleerde)")
    if not ok:
        sys.exit(1)
print("\nALLES OK")
