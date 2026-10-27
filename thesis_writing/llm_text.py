"""Eén aanroep-helper voor de schrijfstappen (27 okt 2026): chat-modellen (gpt-4o) via chat.completions,
redeneermodellen (gpt-5.x, codex, o-reeks) via de Responses-API -- dat laatste is nodig omdat die modellen
hun max-budget deels aan onzichtbare redeneertokens besteden (zie llm_providers.py, gpt-6-sol-incident) en
codex-modellen niet via chat.completions bereikbaar zijn."""
import json
import re
import time


def uses_responses_api(model: str) -> bool:
    m = model.lower()
    return "codex" in m or m.startswith(("gpt-5", "gpt-6", "o3", "o4"))


def _strip_fence(text: str) -> str:
    t = text.strip()
    if t.startswith("```") and t.endswith("```"):
        first = t.find("\n")
        if first != -1:
            return t[first + 1:-3].strip()
    return t


def llm_text(client, model: str, system: str, user: str, max_tokens: int = 2000,
             effort: str = "low", max_retries: int = 2) -> str:
    """Tekstantwoord; herprobeert bij fouten of een leeg/onvolledig antwoord."""
    last = None
    for attempt in range(max_retries + 1):
        try:
            if uses_responses_api(model):
                # Redeneertokens tellen mee in max_output_tokens: ruim extra budget bovenop het zichtbare deel.
                resp = client.responses.create(
                    model=model, instructions=system, input=user,
                    reasoning={"effort": effort}, max_output_tokens=max_tokens * 2 + 6000 + attempt * 6000,
                )
                if getattr(resp, "status", None) == "incomplete":
                    raise ValueError(f"onvolledig antwoord: {getattr(resp, 'incomplete_details', None)}")
                text = resp.output_text or ""
            else:
                resp = client.chat.completions.create(
                    model=model, max_tokens=max_tokens,
                    messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                )
                text = resp.choices[0].message.content or ""
            text = _strip_fence(text)
            if not text:
                raise ValueError("leeg antwoord")
            return text
        except Exception as e:  # noqa: BLE001 -- elke API-/parsefout: opnieuw proberen
            last = e
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"    Poging {attempt + 1} mislukt ({e}), opnieuw over {wait}s...")
                time.sleep(wait)
    raise RuntimeError(f"LLM-aanroep mislukt na {max_retries + 1} pogingen: {last}")


def llm_json(client, model: str, system: str, user: str, max_tokens: int = 4000,
             effort: str = "medium", max_retries: int = 2) -> dict:
    """JSON-antwoord (object). Bij chat-modellen met JSON-modus; anders het eerste {...}-blok uit de tekst."""
    last = None
    for attempt in range(max_retries + 1):
        try:
            if uses_responses_api(model):
                text = llm_text(client, model, system, user, max_tokens=max_tokens, effort=effort, max_retries=0)
            else:
                resp = client.chat.completions.create(
                    model=model, max_tokens=max_tokens, response_format={"type": "json_object"},
                    messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                )
                text = resp.choices[0].message.content or ""
            start, end = text.find("{"), text.rfind("}")
            if start < 0 or end < 0:
                raise ValueError("geen JSON-object in het antwoord")
            return json.loads(text[start:end + 1])
        except Exception as e:  # noqa: BLE001
            last = e
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"    JSON-poging {attempt + 1} mislukt ({e}), opnieuw over {wait}s...")
                time.sleep(wait)
    raise RuntimeError(f"JSON-aanroep mislukt na {max_retries + 1} pogingen: {last}")


def _shrink(o, keep: int, decimals: int):
    """Lange lijsten inkorten (eerste `keep` items + samenvatting), floats afronden."""
    if isinstance(o, float):
        return round(o, decimals)
    if isinstance(o, dict):
        return {k: _shrink(v, keep, decimals) for k, v in o.items()}
    if isinstance(o, list):
        if len(o) <= keep + 1:
            return [_shrink(x, keep, decimals) for x in o]
        head = [_shrink(x, keep, decimals) for x in o[:keep]]
        nums = [x for x in o if isinstance(x, (int, float)) and not isinstance(x, bool)]
        note = f"... ({len(o) - keep} van {len(o)} items weggelaten"
        if len(nums) == len(o):
            note += f"; mean={round(sum(nums) / len(nums), decimals)}, min={round(min(nums), decimals)}, max={round(max(nums), decimals)}"
        return head + [note + ")"]
    return o


def compact_output(output, max_chars: int = 12000) -> str:
    """Ruwe output-JSON zo compact maken dat hij binnen max_chars past; samenvattende velden (dicts) blijven
    behouden, enkel lange per-run/per-epoch-lijsten worden ingekort."""
    text = json.dumps(output, ensure_ascii=False)
    if len(text) <= max_chars:
        return text
    for keep, decimals in ((5, 4), (3, 4), (2, 3), (1, 3), (0, 3)):
        text = json.dumps(_shrink(output, keep, decimals), ensure_ascii=False)
        if len(text) <= max_chars:
            return text
    return text[:max_chars] + f" ... [afgekapt, {len(text) - max_chars} tekens weggelaten]"


def compact_code(code: str, max_chars: int = 12000) -> str:
    """Lege regels en commentaarregels weg; is het dan nog te lang, begin + einde houden."""
    if len(code) <= max_chars:
        return code
    code = "\n".join(l for l in code.splitlines() if l.strip() and not l.lstrip().startswith("#"))
    if len(code) <= max_chars:
        return code
    half = max_chars // 2
    return code[:half] + f"\n# ... [{len(code) - max_chars} tekens code weggelaten; volledige code in de appendix] ...\n" + code[-half:]


def word_count(markdown: str) -> int:
    """Woorden in lopende tekst (koppen, tabelscheidingen en code tellen niet mee)."""
    body = re.sub(r"```.*?```", " ", markdown, flags=re.S)
    lines = [l for l in body.splitlines() if not l.lstrip().startswith("#") and not re.match(r"^\s*\|?[\s:|-]+\|?\s*$", l)]
    return len(re.findall(r"[A-Za-z][A-Za-z'’-]*", " ".join(lines)))
