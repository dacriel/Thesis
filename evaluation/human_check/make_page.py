"""Blind human check, part 2: build labelling.html, one file that works offline (no server, nothing is sent).

The page shows per experiment the plan, what the system itself reported, the results and the code, and per claim the
sentence next to the abstract. It contains no gate decision, no judge output and no LLM label. The functions that are
suggested per step come from word overlap between the step and the code, not from a language model.
"""
import ast
import json
import math
import os
import re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
STOP = set("the and for with that this from each are was were use using used into than both all any per not its their "
           "ensure such as at least should will can may one two step steps experiment".split())


def words(text: str) -> list[str]:
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)
    return [w for w in re.findall(r"[a-z]{3,}", text.lower()) if w not in STOP]


def segments(code: str) -> list[dict]:
    """The code cut into functions/classes and the top-level parts in between, in the original order."""
    lines = code.split("\n")
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return [{"name": "code", "kind": "main", "start": 1, "code": code, "doc": ""}]
    out, pos = [], 1

    def add_main(a, b):
        text = "\n".join(lines[a - 1:b])
        if text.strip():
            out.append({"name": "", "kind": "main", "start": a, "code": text, "doc": ""})

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            start = min([node.lineno] + [d.lineno for d in node.decorator_list])
            add_main(pos, start - 1)
            out.append({"name": node.name, "kind": "def", "start": start,
                        "code": "\n".join(lines[start - 1:node.end_lineno]),
                        "doc": (ast.get_docstring(node) or "").split("\n")[0][:160]})
            pos = node.end_lineno + 1
    add_main(pos, len(lines))
    return out


def suggest(steps: list[str], segs: list[dict]) -> list[list[int]]:
    bags = [Counter(words(s["name"].replace("_", " ") + " " + s["name"].replace("_", " ") + " " + s["code"]))
            for s in segs]
    df = Counter(w for b in bags for w in b)
    idf = {w: math.log(1 + len(bags) / n) for w, n in df.items()}
    out = []
    for step in steps:
        q = set(words(step))
        score = [(sum((1 + math.log(b[w])) * idf[w] for w in q if w in b) / (20 + sum(b.values())) ** 0.4, i)
                 for i, b in enumerate(bags)]
        out.append([i for sc, i in sorted(score, reverse=True)[:3] if sc > 0])
    return out


if __name__ == "__main__":
    with open(os.path.join(HERE, "data.json"), encoding="utf-8") as f:
        data = json.load(f)
    with open(os.path.join(HERE, "steps_en.json"), encoding="utf-8") as f:
        english = json.load(f)          # translations of plans that the pipeline wrote in Dutch
    english["E06"] = english["E02"]     # same plan, other round
    for e in data["experiments"]:
        e["segments"] = segments(e.pop("code"))
        e["steps_en"] = english.get(e["id"], [])
        assert len(e["steps_en"]) in (0, len(e["steps"])), e["id"]
        e["suggested"] = suggest(e["steps_en"] or e["steps"], e["segments"])
    with open(os.path.join(HERE, "page_template.html"), encoding="utf-8") as f:
        html = f.read()
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    for leak in ("gate_accepts", "judge_verdict", "llm_label", "llm_valid", "exec_path", "kwaliteitsronde"):
        assert leak not in blob, leak
    with open(os.path.join(HERE, "labelling.html"), "w", encoding="utf-8") as f:
        f.write(html.replace("/*DATA*/null", blob))
    print("labelling.html written,", round(len(blob) / 1e6, 2), "MB")
