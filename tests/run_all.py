"""Runs all offline tests (no API calls): python tests/run_all.py

The tests get a placeholder API key, so they also run without a .env file and can never make a paid call.
test_bootstrap_sandbox.py needs Docker and is only run with --docker."""
import glob
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
NEEDS_DOCKER = "test_bootstrap_sandbox.py"
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8", "OPENAI_API_KEY": "offline-test"}

def run(path):
    return subprocess.run([sys.executable, path], cwd=os.path.dirname(HERE), capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env=ENV)


tests = sorted(glob.glob(os.path.join(HERE, "test_*.py")))
if "--docker" not in sys.argv:
    tests = [t for t in tests if os.path.basename(t) != NEEDS_DOCKER]
    print(f"SKIP  {NEEDS_DOCKER} (needs Docker, use --docker)")
failed = []
with ThreadPoolExecutor(max_workers=4) as pool:
    for path, result in zip(tests, pool.map(run, tests)):
        name = os.path.basename(path)
        print(f"{'OK  ' if result.returncode == 0 else 'FAIL'}  {name}", flush=True)
        if result.returncode != 0:
            failed.append(name)
            print(result.stdout[-2000:], result.stderr[-2000:])

print("\nAll tests passed." if not failed else f"\nFailed: {', '.join(failed)}")
sys.exit(1 if failed else 0)
