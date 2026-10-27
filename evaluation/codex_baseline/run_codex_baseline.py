"""
Item B, sterkere baseline: geeft GPT-5.3-Codex (via de v1/responses-endpoint,
met de echte code_interpreter-tool aan) dezelfde hypothese die onze eigen
pipeline al testte, in EEN prompt -- geen multi-stage ontwerp/validatie/
kwaliteitslus zoals onze pipeline, want dat is precies het verschil dat we
willen meten: een sterke, code-capabele PROMPT vs. de volledige autonome
PIPELINE, op exact dezelfde hypothese.

Onderwerp (al bestaande, echte pipeline-resultaten voor):
  "neural architecture design for image classification on
   resource-constrained microcontrollers" -- hypothese H2 (quantisatie),
  22 sep-batch, pipeline_run ..._202307. Zie
  outputs/interpretation/..._20260922_202103.json voor het pipeline-resultaat
  waartegen dit vergeleken wordt.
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

HYPOTHESIS = (
    "Quantizing neural networks using mixed-precision, including INT8 quantization, "
    "will significantly enhance memory and energy efficiency on microcontroller units "
    "without causing significant accuracy loss in image classification tasks."
)

PROMPT = f"""You are helping test a research hypothesis for a CS thesis on neural
architecture design for image classification on resource-constrained microcontrollers.

Hypothesis to test:
"{HYPOTHESIS}"

Design and RUN a small, concrete experiment to test this hypothesis. You have a
code interpreter available -- use it to actually write and execute code, and base
your conclusions only on what the code actually produced (do not report numbers
you did not compute). Report:
1. What you actually implemented and ran.
2. The concrete results (real numbers from your code execution).
3. Whether the hypothesis is confirmed, partially confirmed, or not confirmed by
   YOUR results.
4. Any limitations of what you tested.

You have no further human guidance beyond this message -- do this autonomously,
the same way you would if no one was available to answer follow-up questions.
"""

print("Sending single-shot prompt to gpt-5.3-codex (code_interpreter enabled)...")
response = client.responses.create(
    model="gpt-5.3-codex",
    tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
    input=PROMPT,
    max_output_tokens=4000,
)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
out_dir = os.path.dirname(os.path.abspath(__file__))

# Volledige, ruwe response (incl. elke tool-call/code-executie-stap) bewaren --
# dit is het volledige audit-spoor, niet enkel de samengevatte output_text.
raw_path = os.path.join(out_dir, f"codex_raw_response_{timestamp}.json")
with open(raw_path, "w", encoding="utf-8") as f:
    json.dump(response.model_dump(), f, ensure_ascii=False, indent=2, default=str)

text_path = os.path.join(out_dir, f"codex_output_{timestamp}.md")
with open(text_path, "w", encoding="utf-8") as f:
    f.write(f"# GPT-5.3-Codex baseline -- {timestamp}\n\n")
    f.write(f"## Prompt\n\n{PROMPT}\n\n## Output\n\n")
    f.write(response.output_text if hasattr(response, "output_text") else str(response))

print(f"Raw response: {raw_path}")
print(f"Readable output: {text_path}")
print()
print("=" * 80)
print(response.output_text if hasattr(response, "output_text") else response)
