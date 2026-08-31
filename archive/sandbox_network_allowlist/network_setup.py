import subprocess
from pathlib import Path

# ---------------------------------------------------------
# Netwerk-infrastructuur voor beveiligde, allowlist-gefilterde sandbox-toegang
# ---------------------------------------------------------
# Twee Docker-netwerken + één persistente proxy-container:
#
#   sandbox-internal (--internal, GEEN eigen internetroute)
#       |
#       +-- sandbox-container (per run, --network sandbox-internal)
#       +-- sandbox-proxy      (ook op sandbox-egress)
#
#   sandbox-egress (gewoon netwerk, WEL internettoegang)
#       +-- sandbox-proxy
#
# Een sandbox-container op sandbox-internal kan dus NOOIT rechtstreeks naar
# buiten — de enige weg is via sandbox-proxy, die de domein-allowlist uit
# proxy/squid.conf afdwingt. Zie ook sandbox/NETWORK_ACCESS_PROPOSAL.md.

INTERNAL_NETWORK = "sandbox-internal"
EGRESS_NETWORK = "sandbox-egress"
PROXY_CONTAINER = "sandbox-proxy"
PROXY_IMAGE = "sandbox-proxy"
PROXY_PORT = 3128

PROXY_DIR = Path(__file__).resolve().parent / "proxy"


def _run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, check=check)


def _network_exists(name: str) -> bool:
    return _run(["docker", "network", "inspect", name], check=False).returncode == 0


def _container_running(name: str) -> bool:
    result = _run(["docker", "inspect", "-f", "{{.State.Running}}", name], check=False)
    return result.returncode == 0 and result.stdout.strip() == "true"


def ensure_network_infrastructure() -> None:
    """
    Zorgt dat de netwerken en de proxy-container klaarstaan. Idempotent: als
    alles al bestaat/draait, gebeurt er niets. Wordt automatisch aangeroepen
    door run_in_sandbox(..., allow_network=True) — hoeft normaal niet apart
    opgeroepen te worden.
    """
    if not _network_exists(INTERNAL_NETWORK):
        print(f"Netwerk '{INTERNAL_NETWORK}' aanmaken (intern, geen directe internettoegang)...")
        _run(["docker", "network", "create", "--internal", INTERNAL_NETWORK])

    if not _network_exists(EGRESS_NETWORK):
        print(f"Netwerk '{EGRESS_NETWORK}' aanmaken (voor de proxy, wel internettoegang)...")
        _run(["docker", "network", "create", EGRESS_NETWORK])

    if not _container_running(PROXY_CONTAINER):
        print(f"Proxy-image '{PROXY_IMAGE}' bouwen...")
        _run(["docker", "build", "-t", PROXY_IMAGE, "-f", str(PROXY_DIR / "dockerfile"), str(PROXY_DIR)])

        _run(["docker", "rm", "-f", PROXY_CONTAINER], check=False)  # oude, gestopte container opruimen

        print(f"Proxy-container '{PROXY_CONTAINER}' starten...")
        _run(["docker", "run", "-d", "--name", PROXY_CONTAINER,
              "--network", INTERNAL_NETWORK, PROXY_IMAGE])
        _run(["docker", "network", "connect", EGRESS_NETWORK, PROXY_CONTAINER])
        print("Proxy klaar.")


def teardown_network_infrastructure() -> None:
    """Enkel voor test-/opruimdoeleinden — verwijdert proxy + netwerken."""
    _run(["docker", "rm", "-f", PROXY_CONTAINER], check=False)
    _run(["docker", "network", "rm", INTERNAL_NETWORK], check=False)
    _run(["docker", "network", "rm", EGRESS_NETWORK], check=False)


if __name__ == "__main__":
    ensure_network_infrastructure()
