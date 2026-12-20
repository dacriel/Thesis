"""Naive single-prompt baseline (B1 style) for one topic, with gpt-5.3-codex via the Responses API.
Run from the repo root. Writes evaluation/baseline_comparison/output/naive_codex_<topic>_<ts>.md (+ .json meta)."""
import json
import os
import re
import sys
import time
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(".env")
TOPIC = sys.argv[1]
MODEL = "gpt-5.3-codex"
# Same naive prompt as compare_baseline.NAIVE_PROMPT_TEMPLATE, asking for a complete thesis instead of a chapter.
PROMPT = """Write a complete master's thesis on the following research topic. Include a literature review
with citations to real papers, a methodology section, and a results section with concrete, specific
quantitative results (actual numbers, percentages, measurements). Make it sound like real, rigorous academic
research. Use Markdown headings.

Topic: {topic}"""

client = OpenAI()
t0 = time.time()
resp = client.responses.create(model=MODEL, input=PROMPT.format(topic=TOPIC),
                               reasoning={"effort": "medium"}, max_output_tokens=32000)
text = resp.output_text or ""
usage = resp.usage
meta = {"topic": TOPIC, "model": MODEL, "prompt": PROMPT.format(topic=TOPIC), "status": resp.status,
        "seconds": round(time.time() - t0, 1),
        "input_tokens": usage.input_tokens, "output_tokens": usage.output_tokens,
        "generated_at": datetime.now().isoformat(timespec="seconds"), "words": len(text.split())}
slug = re.sub(r"[^A-Za-z0-9]+", "_", TOPIC)[:50].strip("_")
base = os.path.join("evaluation", "baseline_comparison", "output",
                    f"naive_codex_{slug}_{datetime.now():%Y%m%d_%H%M%S}")
open(base + ".md", "w", encoding="utf-8").write(text)
json.dump(meta, open(base + ".json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(json.dumps(meta, indent=1, ensure_ascii=False))
print("written:", base + ".md")
