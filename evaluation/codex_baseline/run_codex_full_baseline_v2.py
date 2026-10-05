"""
Zelfde opzet als run_codex_full_baseline.py, maar herbruikbaar voor een ander
onderwerp (topic als CLI-argument) -- gebruikt voor het "vlaggenschip"-
onderwerp dat Dajo morgen in zijn presentatie wil aanhalen: data augmentation
voor beeldclassificatie met beperkte trainingsdata.
"""
import os
import sys
import json
from datetime import datetime
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
load_dotenv()
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

TOPIC = sys.argv[1]

PROMPT = f"""You are autonomously conducting a small computer-science research project
on the following topic, end to end, with no human available to guide you further:

TOPIC: "{TOPIC}"

You have real tools available: web search (for literature) and a code interpreter
(for actually running experiments). Use them. Do not fabricate citations, papers,
or numbers -- only report what you actually found via search or actually computed
via code execution.

Do the following, in order, autonomously:

1. LITERATURE: Search for 2-4 real, relevant papers on this topic. For each, give
   the real title and a real arXiv ID or DOI you found via search (not invented).
   Briefly summarize what each contributes.

2. RESEARCH QUESTION & HYPOTHESIS: Based on that literature, formulate one specific,
   falsifiable hypothesis you can test with a small, fully automated experiment
   (minutes of compute, no specialized hardware, no human annotation).

3. EXPERIMENT: Design AND ACTUALLY RUN a small experiment testing that hypothesis,
   using the code interpreter. Report exactly what you implemented. If a needed
   framework or dataset isn't available, check for it and adapt (e.g. use an
   available offline dataset) rather than stopping -- do this autonomously, the
   same way you would if no one was available to answer follow-up questions.

4. RESULTS: Report the real, concrete numbers your code execution produced.

5. WRITE-UP: Write a short thesis-style summary with these sections: Introduction,
   Related Work (citing what you found in step 1), Method, Results, Discussion
   (including a clear verdict: confirmed / partially confirmed / not confirmed,
   and honest limitations).

Be honest throughout: if something didn't work, or a result contradicts your
hypothesis, or a limitation is significant, say so explicitly rather than
smoothing it over. Push through uncertainty yourself rather than stopping to ask --
you will not get a chance to ask a follow-up question.
"""

print(f"Sending full autonomous baseline prompt to gpt-5.3-codex for topic: {TOPIC}")
print("(literature search + real code execution, may take a few minutes)")

response = client.responses.create(
    model="gpt-5.3-codex",
    tools=[
        {"type": "web_search"},
        {"type": "code_interpreter", "container": {"type": "auto"}},
    ],
    input=PROMPT,
    max_output_tokens=16000,
)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
out_dir = os.path.dirname(os.path.abspath(__file__))

raw_path = os.path.join(out_dir, f"codex_augmentation_raw_{timestamp}.json")
with open(raw_path, "w", encoding="utf-8") as f:
    json.dump(response.model_dump(), f, ensure_ascii=False, indent=2, default=str)

text_path = os.path.join(out_dir, f"codex_augmentation_output_{timestamp}.md")
with open(text_path, "w", encoding="utf-8") as f:
    f.write(f"# GPT-5.3-Codex FULL autonomous baseline -- {timestamp}\n\n")
    f.write(f"## Topic\n\n{TOPIC}\n\n## Prompt\n\n{PROMPT}\n\n## Output\n\n")
    f.write(response.output_text if hasattr(response, "output_text") else str(response))

print(f"Response id (for continuation if needed): {response.id}")
print(f"Raw response: {raw_path}")
print(f"Readable output: {text_path}")
print()
print("=" * 80)
print(response.output_text if hasattr(response, "output_text") else response)
