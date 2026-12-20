"""Blind human check, part 3: compare the human labels with the gate and with the LLM labels.

    python evaluation/human_check/score_human_check.py labels_A.json [labels_B.json]

The experiments were drawn with equal shares of accepted and rejected rounds, so they need no weights. All claims that
the LLM called not supported are in the sample, the others are a random draw: those are weighted back to 186 claims.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def wilson(k: int, n: int) -> str:
    if not n:
        return "n/a"
    p, z = k / n, 1.96
    mid, half = (p + z * z / (2 * n)) / (1 + z * z / n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return f"{k}/{n} = {p:.1%} (95% CI {mid - half:.1%} to {mid + half:.1%})"


def kappa(pairs: list[tuple]) -> float | None:
    n = len(pairs)
    cats = {x for p in pairs for x in p}
    po = sum(a == b for a, b in pairs) / n
    pe = sum((sum(a == c for a, _ in pairs) / n) * (sum(b == c for _, b in pairs) / n) for c in cats)
    return None if pe == 1 else (po - pe) / (1 - pe)


def compare(name: str, pairs: list[tuple]) -> None:
    if not pairs:
        print(f"  {name}: no labels")
        return
    k = kappa(pairs)
    table = {}
    for p in pairs:
        table[p] = table.get(p, 0) + 1
    print(f"  {name}: agreement {wilson(sum(a == b for a, b in pairs), len(pairs))}, "
          f"kappa {'n/a' if k is None else round(k, 2)}")
    print("     " + ", ".join(f"{a}/{b}: {n}" for (a, b), n in sorted(table.items())))


def main(paths: list[str]) -> None:
    with open(os.path.join(HERE, "_key.json"), encoding="utf-8") as f:
        key = json.load(f)
    gate = {u["id"]: "yes" if u["gate_accepts"] else "no" for u in key["experiments"]}
    llm = {u["id"]: u["llm_valid"] for u in key["experiments"]}
    llm_claim = {c["id"]: c["llm_label"] for c in key["claims"]}
    raters = []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            raters.append(json.load(f))
    exp = [{e["id"]: e for e in r["experiments"] if e["valid"]} for r in raters]
    cla = [{c["id"]: c["label"] for c in r["claims"] if c["label"] and c["label"] != "cannot_tell"} for r in raters]
    for r, e, c in zip(raters, exp, cla):
        minutes = sum(x.get("seconds", 0) for x in r["experiments"] + r["claims"]) / 60
        print(f"\n{r['rater']} (seen labels before: {r['seen_before']}; {minutes:.0f} min; "
              f"{len(e)} experiments, {len(c)} claims)")
        compare("experiments, human/gate", [(x["valid"], gate[i]) for i, x in e.items()])
        compare("experiments, human/LLM", [(x["valid"], llm[i]) for i, x in e.items()])
        wrong = [(i, x["flaw"]) for i, x in e.items() if gate[i] == "yes" and x["severity"] == "severe"]
        print(f"  severe flaws in rounds that the gate accepted: {len(wrong)} {wrong}")
        compare("claims, human/LLM", [(x, llm_claim[i]) for i, x in c.items()])
        shares = {}
        for group in ("not_supported", "other"):
            got = [x for i, x in c.items() if (llm_claim[i] == "not_supported") == (group == "not_supported")]
            if got:
                shares[group] = sum(x == "not_supported" for x in got) / len(got)
                print(f"  LLM '{group}': human says not supported in {wilson(sum(x == 'not_supported' for x in got), len(got))}")
        if len(shares) == 2:
            n = key["claim_strata"]
            print(f"  estimate for all 186 claims: {sum(shares[g] * n[g] for g in shares) / sum(n.values()):.1%} "
                  f"not supported (LLM labels: {n['not_supported'] / sum(n.values()):.1%})")
    if len(raters) == 2:
        print("\nbetween the two raters")
        compare("experiments", [(exp[0][i]["valid"], exp[1][i]["valid"]) for i in exp[0] if i in exp[1]])
        compare("claims", [(cla[0][i], cla[1][i]) for i in cla[0] if i in cla[1]])


if __name__ == "__main__":
    main(sys.argv[1:])
