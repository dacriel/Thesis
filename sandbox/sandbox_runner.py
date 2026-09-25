import subprocess
import os
import json
import uuid
from pathlib import Path

SANDBOX_DIR = Path(__file__).parent
RUNS_DIR = SANDBOX_DIR / "runs"
# Gedeelde, PERSISTENTE pip-cache (25 sep 2026, op vraag van de student: geen
# ad-hoc pre-installeren per topic meer -- dat schaalt niet naar toekomstige,
# heel andere onderwerpen. In plaats daarvan: elke package die de sandbox
# ooit ergens installeert (welk onderwerp dan ook) wordt hier gecached, dus
# de EERSTE keer dat om het even welk onderwerp bv. transformers nodig heeft
# kost een echte download, en ELKE keer daarna (dezelfde run se
# kwaliteitsronden, EN toekomstige, compleet andere onderwerpen/runs) is het
# meteen beschikbaar -- generiek, niet gebonden aan specifieke packagenamen.
PIP_CACHE_DIR = SANDBOX_DIR / "pip_cache"

DOCKER_IMAGE = "research-sandbox"
TIMEOUT_SECONDS = 300
# 512m/1 CPU was voldoende voor sklearn/numpy-schaal werk, maar te krap voor
# een echt (zelfs klein) neuraal netwerk: alleen al 'import torch' kost ~300-
# 400MB, en CPU-training met 1 kern is nodeloos traag. Opgetrokken zodat de
# nieuw beschikbare deep-learning-packages (zie allowed_packages.py) ook
# effectief bruikbaar zijn binnen de timeout, niet enkel installeerbaar.
MEMORY_LIMIT = "2g"
CPU_LIMIT = "2"
PIDS_LIMIT = "100"


def run_in_sandbox(code: str, timeout: int = TIMEOUT_SECONDS, allow_network: bool = False) -> dict:
    """
    Voert een stuk Python-code uit in de gesandboxte Docker-container.

    allow_network: standaard False (--network none, volledig afgesloten). Op True
    krijgt de container **onbeperkte** internettoegang (Docker's standaard
    bridge-netwerk, met NAT) — dit werkte eerder via een domein-allowlist
    (proxy-container + squid.conf), maar dat is bewust losgelaten: zie
    `archive/sandbox_network_allowlist/` voor die aanpak en
    `NETWORK_ACCESS_PROPOSAL.md` voor waarom. Er is dus geen technische grens meer
    op WAT de gegenereerde code mag bereiken zodra allow_network=True — enkel de
    resource-limieten hieronder (memory/cpu/pids/timeout) blijven gelden.

    Geeft een dict terug met:
    - success (bool)
    - stdout (str)
    - stderr (str)
    - return_code (int of None bij timeout)
    - timed_out (bool)
    - run_dir (str): pad naar de map met het script en eventuele output-bestanden
    """
    run_id = str(uuid.uuid4())[:8]
    run_dir = RUNS_DIR / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    PIP_CACHE_DIR.mkdir(parents=True, exist_ok=True)

    script_path = run_dir / "script.py"
    script_path.write_text(code, encoding="utf-8")

    docker_command = [
        "docker", "run", "--rm",
        "-v", f"{run_dir.resolve()}:/app",
        "-v", f"{PIP_CACHE_DIR.resolve()}:/root/.cache/pip",
        "--memory", MEMORY_LIMIT,
        "--cpus", CPU_LIMIT,
        "--pids-limit", PIDS_LIMIT,
    ]

    docker_command += ["--network", "bridge" if allow_network else "none"]

    docker_command += [
        DOCKER_IMAGE,
        "timeout", str(timeout),
        "python", "/app/script.py"
    ]

    try:
        result = subprocess.run(
            docker_command,
            capture_output=True,
            text=True,
            encoding="utf-8", errors="replace",  # zie interpretation/interpret_results.py:
            # zonder dit valt Windows terug op cp1252 en crasht op Unicode-tekens in de
            # containeroutput (bv. pip's voortgangsbalk, sinds de pip-allowlist live
            # installaties toont) -- pas ontdekt bij het testen daarvan.
            timeout=timeout + 10  # kleine marge bovenop de interne timeout
        )
        timed_out = (result.returncode == 124)  # 'timeout'-commando geeft 124 terug bij afbreken

        return {
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "return_code": result.returncode,
            "timed_out": timed_out,
            "run_dir": str(run_dir),
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "stdout": "",
            "stderr": "Sandbox-uitvoering overschreed de externe timeout (mogelijk hing Docker zelf vast).",
            "return_code": None,
            "timed_out": True,
            "run_dir": str(run_dir),
        }


def read_output_file(run_dir: str, filename: str = "output.json") -> dict | None:
    """
    Leest een JSON-outputbestand dat de gegenereerde code zelf zou moeten wegschrijven
    binnen de container (bv. resultaten van het experiment).
    """
    output_path = Path(run_dir) / filename
    if not output_path.exists():
        return None
    with open(output_path, encoding="utf-8") as f:
        return json.load(f)


if __name__ == "__main__":
    # Test 1: normaal, succesvol script
    test_code = """
print("Test vanuit de Python-wrapper!")
import networkx as nx
G = nx.Graph()
G.add_edge(1, 2)
print("Aantal knopen:", G.number_of_nodes())
"""
    result = run_in_sandbox(test_code)
    print("=== TEST 1: normaal script ===")
    print(json.dumps(result, indent=2))

    # Test 2: script met een fout erin
    broken_code = """
print("Dit gaat straks stuk...")
x = 1 / 0
"""
    result2 = run_in_sandbox(broken_code)
    print("\n=== TEST 2: script met fout ===")
    print(json.dumps(result2, indent=2))

    # Test 3: oneindige lus, moet door de timeout afgebroken worden
    infinite_code = """
while True:
    pass
"""
    result3 = run_in_sandbox(infinite_code, timeout=10)
    print("\n=== TEST 3: oneindige lus (moet timeout geven) ===")
    print(json.dumps(result3, indent=2))