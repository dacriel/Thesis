"""Look up the references of the naive single-prompt theses in OpenAlex and arXiv (December 2026).

The naive theses use numbered, IEEE-like references ("1. R. Bayer and E. McCreight, "Title," *Venue*, 1972.").
The E1 audit expects the pipeline's author-year format and takes the italic part as the title, which for these
lists is the venue. This script parses the title from the quotes (or, for author-year entries, the text after
the year) and uses the same strict check as the audit (compare_baseline.verify_reference).

    python evaluation/baseline_comparison/verify_naive_refs.py
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "evaluation"))
sys.path.insert(0, os.path.join(ROOT, "evaluation", "baseline_comparison"))
import run_data  # noqa: E402,F401  (sets the import paths)
import compare_baseline as cb  # noqa: E402

OUT = os.path.join(ROOT, "evaluation", "baseline_comparison", "output", "naive_reference_check.json")
CACHE = os.path.join(ROOT, "evaluation", "grounding_audit", "output", "reference_cache.json")


def reference_lines(text):
    m = re.search(r"^#+\s*\d*\.?\s*(References|Bibliography)\s*$", text, re.M | re.I)
    if not m:
        return []
    lines = []
    for line in text[m.end():].splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("#") or s.startswith("---"):
            break
        lines.append(s)
    return lines


def parse(line):
    s = re.sub(r"^(\[\d+\]|\d+\.|[-*])\s*", "", line).replace("**", "")
    years = re.findall(r"\b(19\d{2}|20[0-2]\d)\b", s)
    year = int(years[-1]) if years else None
    q = re.search(r"[“\"]([^”\"]{8,})[”\"]", s)
    if q:
        title = q.group(1).strip().rstrip(",.")
        authors = s[:q.start()].strip().rstrip(",")
        first = re.split(r",| and | et al", authors)[0].strip()
        surname = first.split()[-1] if first.split() else ""
    else:                                  # author-year: "Surname, A., ... (2018). Title. *Venue*"
        m = re.match(r"(.+?)\((\d{4})[a-z]?\)\.?\s*(.+)", s)
        if m:
            surname = m.group(1).split(",")[0].strip().split()[-1]
            rest = m.group(3)
            it = re.match(r"\*([^*]+)\*", rest)
            title = it.group(1) if it else re.split(r"(?<=[.?!])\s+", rest)[0]
            title = title.strip().rstrip(".")
        else:
            surname, title = "", s
    title = title.replace("–", "-").replace("—", "-")
    return {"raw": line, "first_author": surname, "year": year or 0, "title": title}


def main():
    cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}
    rows = []
    for p in sorted(glob.glob(os.path.join(ROOT, "evaluation", "baseline_comparison", "output", "naive_codex_*.md"))):
        text = open(p, encoding="utf-8").read()
        entries = [parse(l) for l in reference_lines(text)]
        checked = []
        for e in entries:
            key = f"{e['title']}|{e['first_author']}|{e['year']}"
            if key not in cache:
                cache[key] = cb.verify_reference(e)
                with open(CACHE, "w", encoding="utf-8") as f:
                    json.dump(cache, f, indent=1, ensure_ascii=False)
            res = cache[key]
            checked.append({**e, "status": res["status"], "match": (res.get("match") or {}).get("title"),
                            "mismatch": res.get("mismatch")})
        counts = {}
        for c in checked:
            counts[c["status"]] = counts.get(c["status"], 0) + 1
        rows.append({"file": os.path.basename(p), "n": len(checked), "status_counts": counts, "references": checked})
        print(os.path.basename(p)[:60], len(checked), counts, flush=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=1, ensure_ascii=False)
    print("written", OUT)


if __name__ == "__main__":
    main()
