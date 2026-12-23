"""Gedeelde inleesfuncties voor de evaluaties (28 okt 2026): een runverslag (outputs/runs/*.json) omzetten
naar zijn thesis, zijn experimenten en per experiment de opeenvolgende uitvoerrondes (uitvoering +
oordeel van de rechter). Enkel lezen, geen LLM, geen netwerk."""
import json
import os
import re
import sys

THESIS_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _sub in ("", "execution", "thesis_writing", "literature"):
    _p = os.path.join(THESIS_ROOT, _sub)
    if _p not in sys.path:
        sys.path.insert(0, _p)

import paths  # noqa: E402

_ROUND_RE = re.compile(r"^experiment_(\d+)_(execution|interpretation)(?:_kwaliteitsronde(\d+))?$")


def resolve(path: str | None) -> str | None:
    """Pad uit een verslag -> bestaand pad t.o.v. de repo-root (verslagen bewaren '/' of '\\')."""
    if not path:
        return None
    p = path.replace("\\", "/")
    if not os.path.isabs(p):
        p = os.path.join(THESIS_ROOT, p)
    return p if os.path.exists(p) else None


def load_json(path: str):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def run_reports(folder: str = paths.RUNS) -> list[str]:
    root = os.path.join(THESIS_ROOT, folder)
    return sorted(os.path.join(root, f) for f in os.listdir(root) if f.endswith(".json"))


def experiment_rounds(report: dict) -> dict[int, list[dict]]:
    """{experiment-index: [{round, exec_path, interp_path}, ...]} in rondevolgorde (0 = eerste uitvoering)."""
    found: dict[tuple[int, int], dict] = {}
    for name, info in (report.get("stages") or {}).items():
        m = _ROUND_RE.match(name)
        if not m or not isinstance(info, dict):
            continue
        idx, kind, rnd = int(m.group(1)), m.group(2), int(m.group(3) or 0)
        key = "exec_path" if kind == "execution" else "interp_path"
        found.setdefault((idx, rnd), {"round": rnd})[key] = resolve(info.get("path"))
    out: dict[int, list[dict]] = {}
    for (idx, rnd), r in sorted(found.items()):
        out.setdefault(idx, []).append(r)
    return out


def thesis_path(report: dict) -> str | None:
    return resolve((report.get("stages", {}).get("thesis_chapters") or {}).get("json_path"))


def programme_path(report: dict) -> str | None:
    return resolve((report.get("stages", {}).get("research_programme") or {}).get("path"))


def evidence_path(thesis: dict) -> str | None:
    """Bewijstabel naast het literatuurhoofdstuk dat de thesis gebruikte (sinds 26 okt 2026)."""
    chapter = resolve((thesis.get("sources") or {}).get("literature_chapter"))
    if not chapter:
        return None
    ev = chapter[:-3] + "_evidence.json"
    return ev if os.path.exists(ev) else None


def successful_code(exec_report: dict) -> str:
    """Code van de geslaagde poging, anders die van de laatste poging."""
    attempts = exec_report.get("attempts_log") or []
    ok = next((a for a in attempts if a.get("success")), None)
    a = ok or (attempts[-1] if attempts else {})
    return a.get("code") or ""


def successful_stdout(exec_report: dict) -> str:
    attempts = exec_report.get("attempts_log") or []
    ok = next((a for a in attempts if a.get("success")), None)
    a = ok or (attempts[-1] if attempts else {})
    return a.get("stdout") or ""
