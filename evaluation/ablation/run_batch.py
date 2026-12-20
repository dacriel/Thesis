"""Runs a list of evaluation commands one after another while keeping Windows awake (same mechanism as
run_awake.py: SetThreadExecutionState, no setting is changed). Output of each command goes to its own log.

    python evaluation/ablation/run_batch.py <jobs.txt>      (one command per line, '#' for comments)
"""
import ctypes
import os
import subprocess
import sys
import time
from datetime import datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LOGS = os.path.join(ROOT, "evaluation", "ablation", "logs")


def main():
    if os.name == "nt":
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)
    os.makedirs(LOGS, exist_ok=True)
    jobs = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip() and not l.startswith("#")]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"}
    for n, job in enumerate(jobs, 1):
        log = os.path.join(LOGS, f"{datetime.now():%Y%m%d_%H%M%S}_job{n}.log")
        t0 = time.time()
        print(f"[{datetime.now():%H:%M:%S}] job {n}/{len(jobs)}: {job}", flush=True)
        with open(log, "w", encoding="utf-8") as f:
            code = subprocess.call(f'"{sys.executable}" -u {job}', cwd=ROOT, env=env, stdout=f,
                                   stderr=subprocess.STDOUT, shell=True)
        print(f"    exit {code} after {time.time() - t0:.0f}s, log {log}", flush=True)


if __name__ == "__main__":
    main()
