"""Wrapt de echte pip zodat enkel packages van allowed_packages.py
geinstalleerd kunnen worden binnenin de sandbox-container.

BELANGRIJK, zelfde filosofie als de (gearchiveerde) netwerk-allowlist: dit
is een TECHNISCHE grens, geen promptregel -- gegenereerde code die toch een
niet-toegestane package probeert te installeren, lukt dit gewoon niet, ongeacht
wat er in de prompt staat of wat het model "denkt" dat toegestaan is.

Bekende, bewust aanvaarde beperking (zoals ook elders in dit project
gedocumenteerd, bv. NETWORK_ACCESS_PROPOSAL.md): dit vangt de STANDAARD
aanroep ('pip install ...' via het pip-commando) af, maar niet
'python -m pip install ...' (dat laadt het pip-package rechtstreeks, buiten
deze wrapper om). De code-generatie-prompt instrueert daarom expliciet om
ENKEL het 'pip'-commando te gebruiken, nooit '-m pip'.
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from allowed_packages import ALLOWED_PACKAGES_NORMALIZED, normalize  # noqa: E402

REAL_PIP = "/usr/local/bin/pip-real"

# Opties die de allowlist zouden kunnen omzeilen (alternatieve package-index,
# lokale/editable installs, enz.) -- altijd geblokkeerd, ongeacht welke
# packages gevraagd worden.
BLOCKED_FLAG_PREFIXES = (
    "-i", "--index-url", "--extra-index-url", "-f", "--find-links",
    "--trusted-host", "-e", "--editable", "--no-index",
)


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0] != "install":
        # Alle andere subcommando's (list, show, freeze, uninstall, ...)
        # gewoon doorlaten -- enkel 'install' wordt bewaakt.
        return subprocess.call([REAL_PIP] + args)

    rest = args[1:]

    for a in rest:
        if a.startswith(BLOCKED_FLAG_PREFIXES):
            print(f"GEBLOKKEERD (sandbox pip-allowlist): optie '{a}' is niet toegestaan "
                  f"-- zou de packagelijst kunnen omzeilen.", file=sys.stderr)
            return 1

    specs = [a for a in rest if not a.startswith("-")]
    if not specs:
        print("GEBLOKKEERD (sandbox pip-allowlist): geen packagenaam herkend in dit "
              "'pip install'-commando.", file=sys.stderr)
        return 1

    disallowed = [s for s in specs if normalize(s) not in ALLOWED_PACKAGES_NORMALIZED]
    if disallowed:
        print(f"GEBLOKKEERD (sandbox pip-allowlist): {', '.join(disallowed)} staat niet op de "
              f"toegestane packagelijst van deze sandbox. Gebruik enkel packages uit de lijst "
              f"die in de instructies meegegeven werd, of implementeer een alternatief met wat "
              f"wel beschikbaar is.", file=sys.stderr)
        return 1

    return subprocess.call([REAL_PIP] + args)


if __name__ == "__main__":
    sys.exit(main())
