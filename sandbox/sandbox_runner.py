import subprocess
import json
import time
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
# 512m/1 CPU was voldoende voor sklearn/numpy-schaal werk, maar te krap voor
# een echt (zelfs klein) neuraal netwerk: alleen al 'import torch' kost ~300-
# 400MB, en CPU-training met 1 kern is nodeloos traag. Opgetrokken zodat de
# nieuw beschikbare deep-learning-packages (zie allowed_packages.py) ook
# effectief bruikbaar zijn, niet enkel installeerbaar. (Tijd is NIET begrensd: zie SandboxJob.)
MEMORY_LIMIT = "2g"
CPU_LIMIT = "2"
PIDS_LIMIT = "100"


class SandboxJob:
    """
    Een script dat in de Docker-sandbox draait, ZONDER vaste tijdslimiet (4 okt 2026, op vraag van
    de student: een experiment mag zo lang duren als het nodig heeft). Wie het script aanstuurt
    (de agent in execution/agent_executor.py) bewaakt het zelf: via poll()/tail()/seconds_since_output()/
    resource_usage() ziet hij of er nog voortgang is, en met kill() stopt hij het als het hangt of
    verkeerd loopt. stdout/stderr gaan naar logbestanden, zodat je ook tijdens het draaien kunt meelezen.
    """

    def __init__(self, code: str, allow_network: bool = False, workdir: str | None = None):
        run_id = str(uuid.uuid4())[:8]
        self.run_dir = RUNS_DIR / run_id
        self.run_dir.mkdir(parents=True, exist_ok=True)
        PIP_CACHE_DIR.mkdir(parents=True, exist_ok=True)
        (self.run_dir / "script.py").write_text(code, encoding="utf-8")
        self.container = f"sandbox-{run_id}"
        self.started = time.time()
        self.killed = False

        cmd = [
            "docker", "run", "--rm", "--name", self.container,
            "-v", f"{self.run_dir.resolve()}:/app",
            "-v", f"{PIP_CACHE_DIR.resolve()}:/root/.cache/pip",
            "--memory", MEMORY_LIMIT, "--cpus", CPU_LIMIT, "--pids-limit", PIDS_LIMIT,
        ]
        # Optionele PERSISTENTE werkmap (/work), enkel voor verkennende stappen van de agent: zo kan
        # een stap iets cachen (bv. een gedownloade dataset) dat de volgende hergebruikt. De officiele
        # eindrun krijgt GEEN workdir: die moet volledig zelfstandig draaien.
        if workdir:
            Path(workdir).mkdir(parents=True, exist_ok=True)
            cmd += ["-v", f"{Path(workdir).resolve()}:/work"]
        # Netwerk: onbeperkt (bridge) of volledig dicht; zie archive/sandbox_network_allowlist/ voor de
        # eerdere domein-allowlist die bewust is losgelaten.
        cmd += ["--network", "bridge" if allow_network else "none", "-e", "PYTHONUNBUFFERED=1",
                DOCKER_IMAGE, "python", "-u", "/app/script.py"]

        self._out_path, self._err_path = self.run_dir / "stdout.log", self.run_dir / "stderr.log"
        self._out_f, self._err_f = open(self._out_path, "wb"), open(self._err_path, "wb")
        self._proc = subprocess.Popen(cmd, stdout=self._out_f, stderr=self._err_f, stdin=subprocess.DEVNULL)

    # --- toestand ---
    def poll(self) -> int | None:
        rc = self._proc.poll()
        if rc is not None:
            for f in (self._out_f, self._err_f):
                if not f.closed:
                    f.close()
        return rc

    def elapsed(self) -> float:
        return time.time() - self.started

    def wait(self, max_seconds: float) -> bool:
        """Wacht hoogstens max_seconds (enkel de duur van DEZE wachtbeurt, geen limiet op het script).
        True als het script klaar is."""
        end = time.time() + max_seconds
        while time.time() < end:
            if self.poll() is not None:
                return True
            time.sleep(1)
        return self.poll() is not None

    def _read(self, path: Path) -> str:
        try:
            return path.read_bytes().decode("utf-8", errors="replace")
        except OSError:
            return ""

    def stdout(self) -> str:
        return self._read(self._out_path)

    def stderr(self) -> str:
        return self._read(self._err_path)

    def seconds_since_output(self) -> float:
        """Seconden sinds het script voor het laatst iets naar stdout of stderr schreef."""
        times = [p.stat().st_mtime for p in (self._out_path, self._err_path) if p.exists() and p.stat().st_size > 0]
        return time.time() - max(times) if times else self.elapsed()

    def resource_usage(self) -> str:
        """CPU% en geheugen van de lopende container (om 'hangt' van 'rekent' te onderscheiden)."""
        try:
            r = subprocess.run(["docker", "stats", "--no-stream", "--format", "CPU {{.CPUPerc}}, geheugen {{.MemUsage}}",
                                self.container], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20)
            return r.stdout.strip() or "(onbekend)"
        except (subprocess.SubprocessError, OSError):
            return "(onbekend)"

    def kill(self) -> None:
        self.killed = True
        subprocess.run(["docker", "kill", self.container], capture_output=True, timeout=60)
        try:
            self._proc.wait(timeout=30)
        except subprocess.TimeoutExpired:
            self._proc.kill()
        self.poll()

    def result(self) -> dict:
        rc = self.poll()
        return {
            "success": rc == 0 and not self.killed,
            "stdout": self.stdout(),
            "stderr": self.stderr(),
            "return_code": rc,
            "timed_out": False,
            "killed": self.killed,
            "elapsed": round(self.elapsed(), 1),
            "run_dir": str(self.run_dir),
        }


def run_in_sandbox(code: str, timeout: int | None = None, allow_network: bool = False,
                   workdir: str | None = None) -> dict:
    """
    Voert een stuk Python-code uit in de Docker-sandbox en wacht tot het klaar is.
    timeout=None (standaard): GEEN tijdslimiet. Enkel voor eenvoudige/testaanroepen; de pipeline zelf
    gebruikt SandboxJob zodat de agent een lopend script kan bewaken en stoppen.

    Geeft een dict met success, stdout, stderr, return_code, timed_out, killed, elapsed en run_dir.
    """
    job = SandboxJob(code, allow_network=allow_network, workdir=workdir)
    finished = job.wait(timeout) if timeout else job.wait(float("inf"))
    timed_out = False
    if not finished:
        job.kill()
        timed_out = True
    res = job.result()
    res["timed_out"] = timed_out
    return res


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

    # Test 3: oneindige lus, wordt hier met een expliciete timeout afgebroken
    infinite_code = """
while True:
    pass
"""
    result3 = run_in_sandbox(infinite_code, timeout=10)
    print("\n=== TEST 3: oneindige lus (moet timeout geven) ===")
    print(json.dumps(result3, indent=2))