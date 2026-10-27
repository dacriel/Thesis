"""Deterministische convergentiecontrole (27 okt 2026), gedeeld door de agent (zelfcontrole na een geslaagde
eindrun, execution/agent_executor.py) en de rechter (interpretation/interpret_results.py, enforce_consistency).

Aanleiding: in de eerste adaptieve run lag in experiment 1 bij 37 van de 50 runs de beste validatie-epoch op
epoch 7 of 8 van een plafond van 8: de modellen leerden nog toen de training stopte. Toch werd de meting geldig
verklaard (de sanity checks keken enkel naar "loss gedaald" en "boven kans"), en de conclusie "augmentatie helpt
niet" kan net daardoor komen: augmentatie is een regularisator die pas met een ruimer trainingsbudget renderen kan.

De agent rapporteert sindsdien per conditie een gestandaardiseerd veld in output.json:
    "training_convergence": {"<conditie>": {"max_epochs": 30, "patience": 6, "best_epochs": [12, 15, ...]}, ...}
(mag genest zijn, bv. per datagrootte: {"1%": {"<conditie>": {...}}}; patience is optioneel). Een run werd "door
het plafond gestopt" als zijn beste epoch in de laatste max(patience, 10 % van max_epochs, 2) epochs viel: early
stopping kon dan nooit afgaan, dus het model verbeterde mogelijk nog. Gebeurt dat bij meer dan
MAX_AT_CAP_FRACTION van de runs van een conditie, dan is die conditie ondergetraind."""

MAX_AT_CAP_FRACTION = 0.3


def _tail(max_epochs: int, patience: int | None = None) -> int:
    return max(2, -(-max_epochs // 10), patience or 0)  # ceil(10 %), minstens 2, minstens de patience


def iter_convergence_entries(tc, path: str = ""):
    """(conditienaam, entry) voor elk object met max_epochs + best_epochs, op eender welke diepte."""
    if isinstance(tc, dict):
        if "max_epochs" in tc and "best_epochs" in tc:
            yield path or "(alle runs)", tc
            return
        for k, v in tc.items():
            yield from iter_convergence_entries(v, f"{path}/{k}" if path else str(k))


def convergence_summary(output) -> list[dict]:
    """Per conditie: aantal runs, hoeveel tegen het plafond, en of dat te veel is."""
    tc = (output or {}).get("training_convergence") if isinstance(output, dict) else None
    rows = []
    for name, e in iter_convergence_entries(tc):
        try:
            cap = int(e["max_epochs"])
            best = [int(b) for b in e["best_epochs"] if b is not None]
            patience = int(e["patience"]) if e.get("patience") is not None else None
        except (TypeError, ValueError):
            continue
        if cap <= 0 or not best:
            continue
        threshold = max(1, cap - _tail(cap, patience) + 1)   # beste epoch >= threshold = door het plafond gestopt
        at_cap = sum(b >= threshold for b in best)
        rows.append({"condition": name, "max_epochs": cap, "runs": len(best), "at_cap": at_cap,
                     "at_cap_from_epoch": threshold, "undertrained": at_cap / len(best) > MAX_AT_CAP_FRACTION})
    return rows


def convergence_problems(output) -> list[str]:
    """Leesbare problemen (leeg = in orde, of geen training_convergence-veld)."""
    return [f"conditie '{r['condition']}': bij {r['at_cap']} van de {r['runs']} runs lag de beste validatie-epoch "
            f"op of na epoch {r['at_cap_from_epoch']} van maximaal {r['max_epochs']} -- het model leerde nog toen de "
            f"training stopte (ondergetraind)"
            for r in convergence_summary(output) if r["undertrained"]]


def trains_iteratively(code: str) -> bool:
    """Ruwe heuristiek: traint de code over epochs (dan hoort er een training_convergence-veld bij)?"""
    low = (code or "").lower()
    return "epoch" in low and ("backward(" in low or ".fit(" in low or "optimizer" in low)


AGENT_FEEDBACK = ("CONVERGENTIECONTROLE (automatisch, verplicht op te lossen): {problems}. Een vergelijking tussen "
                  "ondergetrainde modellen zegt niets over de hypothese (bv. een regularisatietechniek heeft meer epochs "
                  "nodig om te renderen). Verhoog het epoch-plafond (en zo nodig de patience van early stopping) tot de "
                  "beste epoch bij de meeste runs ruim vóór het plafond ligt, en dien opnieuw in. Moet er tijd "
                  "bespaard worden, verklein dan het aantal condities of de datasetgrootte, niet de training.")

MISSING_FEEDBACK = ("CONVERGENTIECONTROLE: de code traint over epochs, maar output.json bevat geen "
                    "'training_convergence'-veld. Voeg het toe (per conditie {\"max_epochs\": N, \"patience\": P, "
                    "\"best_epochs\": [...]} met de beste validatie-epoch van elke run) en dien opnieuw in.")
