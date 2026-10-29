"""E1 -- Grounding audit (28 okt 2026; zie het evaluatieplan).

Vraag: is elk getal en elke citatie in een gegenereerde thesis herleidbaar tot iets echts?

    python evaluation/grounding_audit/audit_thesis.py --run outputs/runs/<run>.json
    python evaluation/grounding_audit/audit_thesis.py --run outputs/runs/<run>.json --thesis outputs/writing_bench/<x>.json
    python evaluation/grounding_audit/audit_thesis.py --text <baseline>.md          (E2: tekst zonder bronnen)
    python evaluation/grounding_audit/audit_thesis.py --score-claims <..._claims.csv>  (na het labelen)

Drie delen:
1. Getallen: elk getal in de niet-literatuurhoofdstukken wordt opgezocht in de bronnen van de run, in vaste
   volgorde: output (output.json van elke uitvoerronde) > code > ontwerp (specificatie + onderzoeksprogramma)
   > uitvoeringsomgeving > literatuur (bewijstabel + literatuurhoofdstuk). Een getal telt als herleidbaar als
   een bronwaarde (of x100 / /100) er correct naar AFRONDT (strenger dan fact_sheet.NumberIndex, dat ook
   afkappen toelaat).
   KANSNIVEAU: de output van één experiment bevat al snel >10.000 getallen (per run, per epoch), waardoor
   een willekeurig getal als 0.42 bijna altijd ergens "voorkomt" (gemeten 28 okt: ~99% voor 0.xx, ~70% voor
   0.xxx). Daarom schat de audit per getal de kans dat een willekeurig getal met hetzelfde formaat (aantal
   decimalen, grootteorde) toevallig herleidbaar is. De drempel (>= 95% herleidbaar) geldt enkel voor
   ONDERSCHEIDENDE resultaatgetallen (kansniveau <= 20%); voor de rest wordt het kansniveau ernaast gemeld.
   Niet-herleidbare getallen zijn altijd een harde vlag. "Resultaatgetal" = met decimalen of gevolgd door %.
2. Referenties: elke referentie wordt in OpenAlex (en zo nodig arXiv) op titel, eerste auteur en jaar
   opgezocht (compare_baseline.verify_reference), plus een vlag voor niet-papers (figuren, datasets).
   Drempel: 0 referenties die niet bestaan. Citaten in de tekst worden gekoppeld aan de referentielijst.
3. Claims: een willekeurige steekproef van zinnen met een citatie, met het bewijs uit de bewijstabel ernaast,
   als CSV om met de hand te labelen (supported / partly / not_supported). --score-claims berekent daarna
   de drempel (>= 85% supported of partly, <= 5% not_supported).

Geen LLM; enkel OpenAlex/arXiv voor de referenties (gecachet in output/reference_cache.json)."""
import argparse
import bisect
import csv
import json
import math
import os
import random
import re
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from run_data import (THESIS_ROOT, load_json, resolve, experiment_rounds, thesis_path, programme_path,  # noqa: E402
                      evidence_path, successful_code)
from fact_sheet import numbers_in_text, EXECUTION_ENVIRONMENT_FACTS  # noqa: E402

OUT_DIR = os.path.join(THESIS_ROOT, "evaluation", "grounding_audit", "output")
CACHE_PATH = os.path.join(OUT_DIR, "reference_cache.json")

RESULT_CHAPTERS = ["abstract", "extended_abstract", "results", "discussion", "conclusion"]
OTHER_CHAPTERS = ["introduction", "method", "reflection"]
SOURCE_ORDER = ["output", "code", "design", "environment", "literature"]

THRESHOLDS = {"result_numbers_traceable": 0.95, "nonexistent_references": 0, "claims_supported_or_partly": 0.85,
              "claims_not_supported_max": 0.05}

_CITATION_RE = re.compile(r"\(([^()]*\d{4}[a-z]?[^()]*)\)")
_AUTHOR_YEAR_RE = re.compile(r"^[A-ZÀ-ÞĀ-ſ][\w\-']+(?:\s+et al\.?|\s+(?:and|&)\s+[A-ZÀ-ÞĀ-ſ][\w\-']+)?,?\s*\d{4}[a-z]?$")
# Hoofdletters ook met diakritische tekens (Łukasiewicz). Verhalende vorm, zoals de schrijfstap citeert:
# "Flajolet et al. (2007)", "Karppa and Pagh (2022)", "Ertl's (2017)".
_NARRATIVE_RE = re.compile(r"\b([A-ZÀ-ÞĀ-ſ][\w\-]+)(?:'s)?(\s+et al\.?|\s+(?:and|&)\s+[A-ZÀ-ÞĀ-ſ][\w\-]+)?\s*\((\d{4}[a-z]?)\)")


def intext_citations(text: str) -> list[str]:
    """Alle citaten in een tekst, genormaliseerd naar "Naam et al., 2007" (zowel tussen haakjes als verhalend)."""
    found = []
    for group in _CITATION_RE.findall(text or ""):
        for part in group.split(";"):
            if _AUTHOR_YEAR_RE.match(part.strip()):
                found.append(part.strip())
    for name, rest, year in _NARRATIVE_RE.findall(text or ""):
        rest = rest.strip()
        rest = " et al." if rest.startswith("et al") else (f" and {rest.split()[-1]}" if rest else "")
        found.append(f"{name}{rest}, {year}")
    return found


# Niet splitsen na "et al." (anders valt "Flajolet et al. (2007)" in twee zinnen).
_SENTENCE_SPLIT = re.compile(r"(?<!\bal\.)(?<=[.!?])\s+(?=[A-Z(\[])|\n+")


# ---------------------------------------------------------
# Bronnen van een run
# ---------------------------------------------------------

def run_sources(report: dict, thesis: dict) -> dict[str, str]:
    """Categorie -> brontekst waarin een getal uit de thesis moet voorkomen."""
    out, code, design = [], [], []
    for rounds in experiment_rounds(report).values():
        for r in rounds:
            if not r.get("exec_path"):
                continue
            er = load_json(r["exec_path"])
            # Enkel output.json: de schrijfstap krijgt ook geen stdout (die bevat vooral voortgangslogs).
            out.append(json.dumps(er.get("final_output"), ensure_ascii=False))
            code.append(successful_code(er))
            design.append(json.dumps(er.get("spec"), ensure_ascii=False))
    prog = programme_path(report)
    if prog:
        design.append(json.dumps(load_json(prog), ensure_ascii=False))
    design.append(json.dumps(thesis.get("programme"), ensure_ascii=False))
    literature = []
    ev = evidence_path(thesis)
    if ev:
        literature.append(json.dumps(load_json(ev), ensure_ascii=False))
    literature.append(thesis.get("literature_review") or "")
    return {"output": "\n".join(out), "code": "\n".join(code), "design": "\n".join(design),
            "environment": "\n".join(EXECUTION_ENVIRONMENT_FACTS), "literature": "\n".join(literature)}


# ---------------------------------------------------------
# 1. Getallen
# ---------------------------------------------------------

def _sentences(text: str) -> list[str]:
    return [s.strip() for s in _SENTENCE_SPLIT.split(text or "") if s.strip()]


def is_result_number(raw: str, sentence: str) -> bool:
    """Decimaal getal of percentage: wat een meetresultaat kan zijn (geen telling als '10 seeds')."""
    if "." in raw.replace(",", ""):
        return True
    i = sentence.find(raw)
    return i >= 0 and sentence[i + len(raw):].lstrip().startswith(("%", "percent", "percentage"))


_SOURCE_NUM_RE = re.compile(r"\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")
DISCRIMINATIVE_MAX_CHANCE = 0.2
CHANCE_SAMPLES = 400


class TraceIndex:
    """Getallen uit bronteksten; een tekstgetal met d decimalen is herleidbaar als een bronwaarde (of x100,
    /100) er op d decimalen naar afrondt."""

    def __init__(self, *texts: str):
        vals = []
        for t in texts:
            for m in _SOURCE_NUM_RE.findall(t or ""):
                try:
                    v = abs(float(m))
                except ValueError:
                    continue
                vals += [v, v * 100, v / 100]
        self._vals = sorted(vals)

    def contains(self, raw: str) -> bool:
        text = raw.replace(",", "")
        try:
            t = abs(float(text))
        except ValueError:
            return True
        d = len(text.split(".")[1]) if "." in text and "e" not in text.lower() else 0
        tol = 0.5 * 10 ** -d + 1e-9
        i = bisect.bisect_left(self._vals, t - tol)
        return i < len(self._vals) and self._vals[i] <= t + tol


def _format_bucket(raw: str) -> tuple[int, int]:
    text = raw.replace(",", "")
    d = len(text.split(".")[1]) if "." in text and "e" not in text.lower() else 0
    v = abs(float(text))
    return d, (math.floor(math.log10(v)) if v > 0 else -d)


class ChanceEstimator:
    """Kans dat een willekeurig getal met hetzelfde formaat (decimalen, grootteorde) toevallig herleidbaar is."""

    def __init__(self, index: TraceIndex, seed: int = 0):
        self.index, self.cache, self.rng = index, {}, random.Random(seed)

    def __call__(self, raw: str) -> float:
        b = _format_bucket(raw)
        if b not in self.cache:
            d, e = b
            lo, hi = 10.0 ** e, 10.0 ** (e + 1)
            hits = sum(self.index.contains(f"{self.rng.uniform(lo, hi):.{d}f}") for _ in range(CHANCE_SAMPLES))
            self.cache[b] = hits / CHANCE_SAMPLES
        return self.cache[b]


def trace_numbers(chapters: dict[str, str], sources: dict[str, str]) -> dict:
    indexes = {c: TraceIndex(sources.get(c, "")) for c in SOURCE_ORDER}
    chance = ChanceEstimator(TraceIndex(*(sources.get(c, "") for c in SOURCE_ORDER)))
    per_chapter, untraced, result_numbers = {}, [], []
    for ch, text in chapters.items():
        stats = {"numbers": 0, "traced": 0, "result_numbers": 0, "result_traced": 0,
                 "by_source": {c: 0 for c in SOURCE_ORDER}}
        for sent in _sentences(text):
            if sent.lstrip().startswith("#"):
                continue
            for raw in numbers_in_text(sent):
                result = is_result_number(raw, sent)
                source = next((c for c in SOURCE_ORDER if indexes[c].contains(raw)), None)
                stats["numbers"] += 1
                stats["traced"] += bool(source)
                if source:
                    stats["by_source"][source] += 1
                else:
                    untraced.append({"chapter": ch, "number": raw, "result_number": result, "sentence": sent[:400]})
                if result:
                    stats["result_numbers"] += 1
                    stats["result_traced"] += bool(source)
                    if ch in RESULT_CHAPTERS:
                        result_numbers.append({"traced": bool(source), "chance": chance(raw)})
        per_chapter[ch] = stats

    def share(rows):
        return round(sum(r["traced"] for r in rows) / len(rows), 4) if rows else None

    discriminative = [r for r in result_numbers if r["chance"] <= DISCRIMINATIVE_MAX_CHANCE]
    n_all = sum(s["numbers"] for s in per_chapter.values())
    return {"per_chapter": per_chapter,
            "result_numbers_in_result_chapters": len(result_numbers),
            "result_numbers_traceable_share": share(result_numbers),
            "result_numbers_expected_by_chance": (round(sum(r["chance"] for r in result_numbers) / len(result_numbers), 4)
                                                  if result_numbers else None),
            "discriminative_result_numbers": len(discriminative),
            "discriminative_traceable_share": share(discriminative),
            "all_numbers": n_all,
            "all_numbers_traceable_share": (round(sum(s["traced"] for s in per_chapter.values()) / n_all, 4)
                                            if n_all else None),
            "untraced": untraced}


# ---------------------------------------------------------
# 2. Referenties en citaten
# ---------------------------------------------------------

def _load_cache() -> dict:
    return load_json(CACHE_PATH) if os.path.exists(CACHE_PATH) else {}


def _save_cache(cache: dict):
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=1, ensure_ascii=False)


def check_references(references_text: str, cited_text: str, offline: bool = False) -> dict:
    sys.path.insert(0, os.path.join(THESIS_ROOT, "evaluation", "baseline_comparison"))
    import compare_baseline as cb
    from openalex import looks_like_non_paper

    entries = cb.extract_reference_entries(references_text or "")
    for e in entries:
        # De pipeline zet de titel cursief: die vorm is betrouwbaarder dan knippen op de eerste punt (een titel die
        # op een afkorting eindigt, zoals "... and PCSA.", nam anders de link en de noot mee in de zoekopdracht).
        m = re.search(r"\*([^*]+)\*", e["raw"])
        if m:
            e["title"] = m.group(1).strip().rstrip(".")
    cache = _load_cache()
    checked = []
    for e in entries:
        key = f"{e['title']}|{e['first_author']}|{e['year']}"
        if key not in cache and not offline:
            cache[key] = cb.verify_reference(e)
            _save_cache(cache)
        res = cache.get(key) or {"status": "not_checked"}
        checked.append({**{k: e[k] for k in ("first_author", "year", "title")}, "status": res["status"],
                        "non_paper": looks_like_non_paper(e["title"]),
                        "match_title": (res.get("match") or {}).get("title")})
    counts = {}
    for c in checked:
        counts[c["status"]] = counts.get(c["status"], 0) + 1
    citations = sorted(set(intext_citations(cited_text)))
    # Eigen koppeling (familienaam van de eerste auteur + jaar): die van compare_baseline aanvaardt enkel A-Z.
    from openalex import normalize as _n
    linked = {}
    for c in citations:
        m = re.match(r"^(\S+)(?:\s+et al\.?|\s+(?:and|&)\s+\S+)?,?\s*(\d{4})", c)
        name, year = (m.group(1), int(m.group(2))) if m else ("", 0)
        linked[c] = next((i for i, e in enumerate(entries)
                          # familienaam = einde van de naam ("Al-Arbo" -> "al arbo", ook bij meerdelige namen)
                          if _n(name) and f" {_n(e['first_author'])}".endswith(f" {_n(name)}") and e["year"] == year),
                         None)
    return {"n_references": len(entries), "status_counts": counts,
            "nonexistent": sum(1 for c in checked if c["status"] == "not_found"),
            "non_papers": [c["title"] for c in checked if c["non_paper"]],
            "references": checked,
            "n_intext_citations": len(citations),
            "intext_without_reference": sorted(c for c, i in linked.items() if i is None)}


# ---------------------------------------------------------
# 3. Claimsteekproef
# ---------------------------------------------------------

def _norm_cite(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower().replace("et al", ""))


def claim_sample(chapters: dict[str, str], evidence: list[dict], n: int, seed: int) -> list[dict]:
    by_cite = {_norm_cite(e.get("cite_as", "")): e for e in evidence}
    cands = []
    for ch, text in chapters.items():
        for sent in _sentences(text):
            if sent.lstrip().startswith("#"):
                continue
            for cite in dict.fromkeys(intext_citations(sent)):
                cands.append((ch, sent, cite))
    random.Random(seed).shuffle(cands)
    rows = []
    for i, (ch, sent, cite) in enumerate(cands[:n], start=1):
        ev = by_cite.get(_norm_cite(f"({cite})")) or {}
        rows.append({"id": i, "chapter": ch, "sentence": sent[:600], "citation": cite,
                     "paper_title": ev.get("title", "(niet in de bewijstabel)"), "paper_link": ev.get("paper_id", ""),
                     "evidence_methodology": (ev.get("methodology") or "")[:1500],
                     "evidence_results": (ev.get("results") or "")[:1500],
                     "label": "", "note": ""})
    return rows


def write_claims_csv(rows: list[dict], path: str):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["id"], delimiter=";")
        w.writeheader()
        w.writerows(rows)


def score_claims(path: str) -> dict:
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    labels = [r["label"].strip().lower() for r in rows if r.get("label", "").strip()]
    n = len(labels)
    if not n:
        return {"labelled": 0, "message": "nog geen labels ingevuld (kolom 'label')"}
    unknown = sorted({l for l in labels if l not in ("supported", "partly", "not_supported")})
    ok = sum(l in ("supported", "partly") for l in labels) / n
    bad = sum(l == "not_supported" for l in labels) / n
    return {"labelled": n, "of": len(rows), "supported_or_partly": round(ok, 3), "not_supported": round(bad, 3),
            "unknown_labels": unknown,
            "pass": ok >= THRESHOLDS["claims_supported_or_partly"] and bad <= THRESHOLDS["claims_not_supported_max"]}


# ---------------------------------------------------------
# Alles samen
# ---------------------------------------------------------

def audit(chapters: dict[str, str], references_text: str, sources: dict[str, str], evidence: list[dict],
          claims: int = 30, seed: int = 0, offline: bool = False) -> tuple[dict, list[dict]]:
    numbers = trace_numbers({c: chapters.get(c) or "" for c in RESULT_CHAPTERS + OTHER_CHAPTERS}, sources)
    cited_text = "\n".join(chapters.get(c) or "" for c in RESULT_CHAPTERS + OTHER_CHAPTERS + ["literature_review"])
    refs = check_references(references_text, cited_text, offline=offline)
    rows = claim_sample({c: chapters.get(c) or "" for c in ["literature_review"] + RESULT_CHAPTERS + OTHER_CHAPTERS},
                        evidence, claims, seed)
    share = numbers["discriminative_traceable_share"]
    checks = {
        "discriminative_result_numbers_traceable": {
            "value": share, "threshold": f">= {THRESHOLDS['result_numbers_traceable']} (n={numbers['discriminative_result_numbers']})",
            "pass": share is not None and share >= THRESHOLDS["result_numbers_traceable"]},
        "nonexistent_references": {"value": refs["nonexistent"], "threshold": "== 0",
                                   "pass": refs["nonexistent"] == 0 and "not_checked" not in refs["status_counts"]},
        "claims": {"value": "zie --score-claims na het labelen", "pass": None},
    }
    return {"numbers": numbers, "references": refs, "checks": checks, "n_claims_sampled": len(rows)}, rows


def render_markdown(name: str, result: dict) -> str:
    n, r = result["numbers"], result["references"]
    lines = [f"# Grounding audit — {name}", "", f"Gegenereerd: {result['generated_at']}", "", "## Drempels", "",
             "| Controle | Waarde | Drempel | Gehaald |", "| --- | --- | --- | --- |"]
    for k, c in result["checks"].items():
        lines.append(f"| {k} | {c['value']} | {c.get('threshold', '')} | {c['pass']} |")
    lines += ["", "## Getallen", "",
              f"Resultaatgetallen in de resultaathoofdstukken: {n['result_numbers_in_result_chapters']}, herleidbaar "
              f"{n['result_numbers_traceable_share']} (bij toeval verwacht: {n['result_numbers_expected_by_chance']}). "
              f"Onderscheidend (kansniveau <= {DISCRIMINATIVE_MAX_CHANCE}): {n['discriminative_result_numbers']}, "
              f"herleidbaar {n['discriminative_traceable_share']}.", "",
              "| Hoofdstuk | Getallen | Herleidbaar | Resultaatgetallen | Herleidbaar | " + " | ".join(SOURCE_ORDER) + " |",
              "| --- | --- | --- | --- | --- | " + " | ".join("---" for _ in SOURCE_ORDER) + " |"]
    for ch, s in n["per_chapter"].items():
        if s["numbers"]:
            lines.append(f"| {ch} | {s['numbers']} | {s['traced']} | {s['result_numbers']} | {s['result_traced']} | "
                         + " | ".join(str(s["by_source"][c]) for c in SOURCE_ORDER) + " |")
    lines += ["", f"Niet herleidbaar ({len(n['untraced'])}):", ""]
    lines += [f"- [{u['chapter']}] **{u['number']}**{' (resultaat)' if u['result_number'] else ''}: {u['sentence'][:200]}"
              for u in n["untraced"][:60]]
    lines += ["", "## Referenties", "", f"{r['n_references']} referenties: {r['status_counts']}.",
              f"Niet-papers (figuur, dataset, ...): {len(r['non_papers'])}.",
              f"Citaten in de tekst: {r['n_intext_citations']}, zonder referentie: {len(r['intext_without_reference'])}.", ""]
    lines += [f"- {x['status']}: {x['first_author']} ({x['year']}) {x['title']}" for x in r["references"]
              if x["status"] != "verified" or x["non_paper"]]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--run", help="runverslag in outputs/runs/")
    src.add_argument("--text", help="losse tekst (bv. een baseline) zonder bronnen")
    src.add_argument("--score-claims", help="gelabelde claims-CSV scoren")
    ap.add_argument("--thesis", help="andere thesis-JSON voor deze run (bv. uit outputs/writing_bench/)")
    ap.add_argument("--claims", type=int, default=30)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--offline", action="store_true", help="referenties enkel uit de cache, geen netwerk")
    args = ap.parse_args()

    if args.score_claims:
        print(json.dumps(score_claims(args.score_claims), indent=1, ensure_ascii=False))
        return

    if args.run:
        report = load_json(resolve(args.run) or args.run)
        tpath = resolve(args.thesis) if args.thesis else thesis_path(report)
        if not tpath:
            raise SystemExit("Geen thesis gevonden voor deze run (geef --thesis).")
        thesis = load_json(tpath)
        chapters = {k: v for k, v in thesis.items() if isinstance(v, str)}
        sources = run_sources(report, thesis)
        evp = evidence_path(thesis)
        evidence = load_json(evp) if evp else []
        name = os.path.splitext(os.path.basename(tpath))[0]
        refs_text = thesis.get("references") or ""
    else:
        with open(args.text, encoding="utf-8") as f:
            text = f.read()
        chapters = {"results": text}    # één blok: alle getallen tellen als te herleiden
        sources, evidence, refs_text = {}, [], text
        name = os.path.splitext(os.path.basename(args.text))[0]
        tpath = args.text

    result, rows = audit(chapters, refs_text, sources, evidence, args.claims, args.seed, args.offline)
    result = {"source": os.path.relpath(tpath, THESIS_ROOT), "generated_at": datetime.now().isoformat(), **result}
    os.makedirs(OUT_DIR, exist_ok=True)
    stem = os.path.join(OUT_DIR, f"{name[:60]}_{datetime.now():%Y%m%d_%H%M%S}")
    with open(stem + "_audit.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    with open(stem + "_audit.md", "w", encoding="utf-8") as f:
        f.write(render_markdown(name, result))
    if rows:
        write_claims_csv(rows, stem + "_claims.csv")
    n = result["numbers"]
    print(f"Resultaatgetallen herleidbaar: {n['result_numbers_traceable_share']} (n={n['result_numbers_in_result_chapters']}, "
          f"bij toeval verwacht {n['result_numbers_expected_by_chance']}); onderscheidend: "
          f"{n['discriminative_traceable_share']} (n={n['discriminative_result_numbers']}); "
          f"niet herleidbaar in totaal: {len(n['untraced'])} van {n['all_numbers']}")
    print(f"Referenties: {result['references']['status_counts']}; niet-papers: {len(result['references']['non_papers'])}")
    print(f"Claims in de steekproef: {len(rows)}")
    print("Drempels:", {k: c["pass"] for k, c in result["checks"].items()})
    print(f"Verslag: {stem}_audit.md")


if __name__ == "__main__":
    main()
