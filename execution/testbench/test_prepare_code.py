"""Offline regressietest (geen API, geen Docker) voor de deterministische code-voorbereiding
en foutcontext in execute_experiment.py. Draaien: python execution/testbench/test_prepare_code.py"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "execution"))
sys.path.insert(0, ROOT)
import execute_experiment as ee  # noqa: E402

fails = []


def check(name, cond, detail=""):
    print(("OK   " if cond else "FAIL ") + name + (f"  -> {detail}" if detail and not cond else ""))
    if not cond:
        fails.append(name)


# 1. vergeten `import subprocess`, np/pd-aliassen, third-party imports
code = '''import numpy as np
from transformers import AutoModel
import sklearn
from PIL import Image
df = pd.DataFrame({"a": [1]})
subprocess.run(["echo", "hi"])
print(np.zeros(2))
'''
prepared, fixes, offset, err = ee.prepare_code(code)
check("geen syntaxfout", err is None, err)
check("auto-import subprocess + pd", "import subprocess" in prepared and "import pandas as pd" in prepared, prepared[:400])
pkgs_line = [l for l in prepared.split("\n") if l.startswith("_PKGS = ")][0]
check("pip-bootstrap bevat transformers + pillow, niet sklearn/numpy",
      "'transformers'" in pkgs_line and "'pillow'" in pkgs_line and "scikit-learn" not in pkgs_line and "numpy" not in pkgs_line,
      pkgs_line)
check("line_offset klopt", offset == len(prepared.split("\n")) - len(code.split("\n")) and offset > 0, offset)
check("oorspronkelijke code onaangetast aan het eind", prepared.endswith(code), prepared[-120:])
compile(prepared, "script.py", "exec")  # moet geldige Python blijven
check("voorbereide code compileert", True)

# 2. enkel stdlib/preinstalled -> geen bootstrap
p2, f2, o2, e2 = ee.prepare_code("import json, numpy as np\nprint(json.dumps({}))\n")
check("geen bootstrap bij enkel stdlib/preinstalled (wel de pip-freeze-afsluiter)", "pip install" not in p2 and "pip_freeze.txt" in p2 and f2 == [], f2)

# 3. syntaxfout
_, _, _, e3 = ee.prepare_code("def f(:\n  pass\n")
check("syntaxfout gedetecteerd", e3 is not None and "SyntaxError" in e3, e3)

# 4. __future__ blijft bovenaan
p4, _, _, _ = ee.prepare_code("from __future__ import annotations\nimport transformers\n")
check("__future__ blijft eerste statement", p4.lstrip().startswith("from __future__"), p4[:80])
compile(p4, "s.py", "exec")

# 5. foutcontext: door de agent gestopt script met voortgangsbalk-spam
spam = "\n".join(f"{x/10:.1f}%" for x in range(130, 170))
res = {"stderr": spam, "stdout": "Downloading the image dataset...\n", "killed": True, "elapsed": 600}
ctx = ee.build_error_context(res, raw_code="x=1", line_offset=0)
check("gestopt-context: geen percentage-spam, wel 'TRAGE DOWNLOAD'", "13.0%" not in ctx and "TRAGE DOWNLOAD" in ctx, ctx[:300])
check("gestopt-context noemt de duur", "[GESTOPT]" in ctx and "600" in ctx)

# 6. foutcontext: crash met falende regel, rekening houdend met offset
raw = "\n".join(f"line{i} = {i}" for i in range(1, 21))
stderr = 'Traceback (most recent call last):\n  File "/app/script.py", line 17, in <module>\nValueError: Expected input batch_size (16) to match target batch_size (64).'
ctx2 = ee.build_error_context({"stderr": stderr, "stdout": "", "killed": False}, raw_code=raw, line_offset=5)
check("falende regel gemapt op eigen code (17-5=12)", ">>   12| line12 = 12" in ctx2, ctx2)
check("shape-hint herkend", "TENSOR-VORM" in ee._targeted_hint(ctx2))

# 7. foutcategorie
check("classify ValueError", ee.classify_error(stderr) == "ValueError")
check("classify gestopt", ee.classify_error("", killed=True) == "door agent gestopt")

print("\n" + ("ALLES OK" if not fails else f"{len(fails)} MISLUKT: {fails}"))
sys.exit(1 if fails else 0)
