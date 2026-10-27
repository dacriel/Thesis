"""Start run_pipeline.py en houd Windows wakker zolang de run loopt.

Gebruik (vanuit de Thesis-rootmap, met dezelfde argumenten als run_pipeline.py):
    python run_awake.py "graph coloring algorithm optimization"
    python run_awake.py --resume <run_id>

Waarom: een volledige run met de agent duurt uren, en Windows gaat na enkele minuten zonder
invoer in slaapstand -- dan bevriezen Docker en de API-verbindingen en faalt de run. Dit script
vraagt Windows via SetThreadExecutionState om niet in slaapstand te gaan (zelfde mechanisme als een
videospeler; er wordt GEEN instelling gewijzigd, en het verzoek vervalt vanzelf als dit proces
stopt). Een dichtgeklapte laptop gaat wel nog in slaapstand: laat het deksel open.

Alle output gaat naar het scherm EN naar outputs/runs/console_logs/<timestamp>.log.
"""
import ctypes
import os
import subprocess
import sys
from datetime import datetime
import paths  # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
ES_CONTINUOUS, ES_SYSTEM_REQUIRED = 0x80000000, 0x00000001


def main() -> int:
    if os.name == "nt":
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
    log_dir = os.path.join(ROOT, paths.CONSOLE_LOGS)
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, f"{datetime.now():%Y%m%d_%H%M%S}.log")
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"}
    print(f"Slaapstand geblokkeerd zolang de run loopt. Log: {log_path}\n", flush=True)
    try:
        with open(log_path, "w", encoding="utf-8") as log:
            proc = subprocess.Popen([sys.executable, "-u", "run_pipeline.py", *sys.argv[1:]],
                                    cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, encoding="utf-8", errors="replace")
            for line in proc.stdout:
                sys.stdout.write(line)
                sys.stdout.flush()
                log.write(line)
                log.flush()
            rc = proc.wait()
    finally:
        if os.name == "nt":
            ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
    print(f"\nKlaar (exit {rc}). Slaapstand weer normaal. Log: {log_path}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
