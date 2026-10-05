"""
Vervolgbeurt op run_codex_full_baseline.py: Codex stopte zichzelf omdat het niet
zeker was of een DL-framework beschikbaar was, en stelde zelf 3 vervolgstappen
voor. Dit script geeft enkel een minimale "ga verder zoals je zelf voorstelde"-
duw (geen nieuwe informatie/sturing) via previous_response_id, om te zien of
het autonoom kan afronden binnen dezelfde sessie.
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

PREVIOUS_RESPONSE_ID = sys.argv[1]

print(f"Continuing response {PREVIOUS_RESPONSE_ID} ...")
response = client.responses.create(
    model="gpt-5.3-codex",
    previous_response_id=PREVIOUS_RESPONSE_ID,
    tools=[
        {"type": "web_search"},
        {"type": "code_interpreter", "container": {"type": "auto"}},
    ],
    input="Continue exactly as you proposed. Do it now, autonomously, and give the final results and verdict.",
    max_output_tokens=16000,
)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
out_dir = os.path.dirname(os.path.abspath(__file__))

raw_path = os.path.join(out_dir, f"codex_FULL_continued_raw_{timestamp}.json")
with open(raw_path, "w", encoding="utf-8") as f:
    json.dump(response.model_dump(), f, ensure_ascii=False, indent=2, default=str)

text_path = os.path.join(out_dir, f"codex_FULL_continued_{timestamp}.md")
with open(text_path, "w", encoding="utf-8") as f:
    f.write(f"# GPT-5.3-Codex FULL autonomous baseline -- CONTINUED -- {timestamp}\n\n")
    f.write(response.output_text if hasattr(response, "output_text") else str(response))

print(f"Raw response: {raw_path}")
print(f"Readable output: {text_path}")
print()
print("=" * 80)
print(response.output_text if hasattr(response, "output_text") else response)
