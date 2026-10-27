"""Controles op geschreven thesistekst + herstellus (27 okt 2026).

Zelfde recept als de literatuurstudie v2: eerst deterministische controles (lengte, elk getal terug te vinden
in de bronnen, citaties enkel uit de bewijstabel, verboden meta-zinnen, oordeelwoorden die met de rechter
kloppen), dan een LLM-controle die elke bewering toetst aan de gegeven feiten. Faalt een sectie, dan wordt ze
herschreven met de concrete problemen als feedback (hoogstens MAX_REPAIR_ROUNDS keer); de beste versie blijft."""
import re
from dataclasses import dataclass, field

from fact_sheet import NumberIndex, unverified_numbers
from llm_text import llm_json, llm_text, word_count

MAX_REPAIR_ROUNDS = 2

BANNED_PHRASES = [
    "none of the reviewed papers appear across multiple",
    "as an ai", "as a language model", "in this section we will", "in this chapter, we will delve",
    "delve into", "it is important to note that", "the extraction note", "according to the facts",
    "fact sheet", "the provided information", "the given information", "the provided data",
]


@dataclass
class Section:
    key: str                       # uniek, bv. "method.exp2.data"
    heading: str                   # Markdown-kop, bv. "### Data" ("" = geen kop)
    instructions: str              # wat deze sectie moet doen (en wat NIET, omdat een andere sectie het doet)
    facts: str                     # het ENIGE materiaal waarop de sectie mag steunen
    min_words: int
    max_words: int
    allowed_citations: set | None = None   # None = citeren verboden; set van genormaliseerde (naam, jaar)
    require_table: bool = False
    extra_checks: list = field(default_factory=list)   # functies text -> list[str] problemen
    number_index: NumberIndex | None = None            # strengere/andere getallenbron dan ctx.number_index


@dataclass
class Context:
    client: object
    writer_model: str
    check_client: object
    check_model: str
    number_index: NumberIndex
    verdicts: dict                 # {experiment_index: "confirmed"/"rejected"/"inconclusive"}
    style: str = ""                # gedeelde stijlregels voor alle secties
    log: list = field(default_factory=list)


# ---------------------------------------------------------
# Deterministische controles
# ---------------------------------------------------------

def norm_name(name: str) -> str:
    return re.sub(r"[^a-z]", "", name.lower())


def citation_key(cite_as: str) -> tuple[str, str] | None:
    """'(Kumar et al., 2025)' -> ('kumar', '2025')."""
    m = re.search(r"([A-Za-zÀ-ÿ'’-]+)(?:\s+et al\.?|\s+(?:and|&)\s+[A-Za-zÀ-ÿ'’-]+)?,?\s*\(?(\d{4})", cite_as)
    return (norm_name(m.group(1)), m.group(2)) if m else None


_CITE_PATTERNS = [
    # (Kumar et al., 2025), (Gao, 2025), (Kumar & Li, 2020); ook meerdere in één haakje gescheiden door ;
    re.compile(r"\(([^()]*?\b\d{4}[a-z]?)\)"),
    # Kumar et al. (2025), Gao (2025), Kumar and Li (2020)
    re.compile(r"([A-Z][A-Za-zÀ-ÿ'’-]+(?:\s+et al\.?|\s+(?:and|&)\s+[A-Z][A-Za-zÀ-ÿ'’-]+)?)\s*\((\d{4})[a-z]?\)"),
]


def citations_in_text(text: str) -> list[tuple[str, str, str]]:
    """(naam, jaar, zoals geschreven) voor elke auteur-jaar-citatie in de tekst."""
    found = []
    for m in _CITE_PATTERNS[0].finditer(text):
        for part in m.group(1).split(";"):
            pm = re.search(r"([A-Z][A-Za-zÀ-ÿ'’-]+)(?:\s+et al\.?|\s+(?:and|&)\s+[A-Z][A-Za-zÀ-ÿ'’-]+)?,\s*(\d{4})", part)
            if pm:
                found.append((norm_name(pm.group(1)), pm.group(2), part.strip()))
    for m in _CITE_PATTERNS[1].finditer(text):
        first = m.group(1).split()[0]
        found.append((norm_name(first), m.group(2), m.group(0)))
    return found


def _sentences(text: str) -> list[str]:
    return re.split(r"(?<=[.!?])\s+", text)


def verdict_problems(text: str, verdicts: dict) -> list[str]:
    """'inconclusive'/'confirmed' over een hypothese terwijl geen enkel experiment dat oordeel kreeg."""
    problems = []
    present = set(verdicts.values())
    for word, verdict in (("inconclusive", "inconclusive"), ("confirmed", "confirmed")):
        if verdict in present:
            continue
        for s in _sentences(text):
            low = s.lower()
            # Een opsomming van de mogelijke oordelen ("confirmed, rejected or inconclusive") is geen oordeel.
            if sum(w in low for w in ("confirmed", "rejected", "inconclusive")) >= 2:
                continue
            if word in low and "hypothes" in low and " not " not in f" {low} ":
                problems.append(f"The text calls a hypothesis '{word}', but the judge's verdicts are "
                                f"{sorted(present)}: \"{s.strip()[:200]}\"")
                break
    return problems


def deterministic_problems(text: str, section: Section, ctx: Context) -> list[str]:
    problems = []
    n = word_count(text)
    if n < section.min_words:
        problems.append(f"Too short: {n} words, at least {section.min_words} required. Add concrete detail from "
                        f"the facts that is not yet used; do not pad.")
    elif n > section.max_words * 1.25:
        problems.append(f"Too long: {n} words, at most {section.max_words}.")
    bad = unverified_numbers(text, section.number_index or ctx.number_index)
    if bad:
        problems.append(f"These numbers do not occur in the facts and may not be used (no own calculations, no "
                        f"invented values): {', '.join(sorted(set(bad))[:15])}")
    cites = citations_in_text(text)
    if cites:
        allowed = section.allowed_citations or set()
        wrong = sorted({c[2] for c in cites if (c[0], c[1]) not in allowed})
        if wrong:
            problems.append("Citations that are not allowed here (only the listed papers may be cited, in the given "
                            "form): " + "; ".join(wrong[:10]))
    low = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in low:
            problems.append(f"Remove the phrase \"{phrase}\" (meta-text or filler).")
    if section.require_table and not re.search(r"^\s*\|.*\|\s*$", text, re.M):
        problems.append("A Markdown table with one row per condition is required.")
    problems += verdict_problems(text, ctx.verdicts)
    for check in section.extra_checks:
        problems += check(text)
    return problems


# ---------------------------------------------------------
# LLM-controle: elke bewering toetsen aan de feiten
# ---------------------------------------------------------

CLAIM_CHECK_PROMPT = """You check one section of an autonomously written master's thesis against the ONLY
material the writer was allowed to use (FACTS). List real problems only:
- a claim that is not supported by the FACTS (invented detail, tool, dataset, number, reason, or literature claim);
- a statement that contradicts the FACTS (e.g. wrong data source, wrong verdict, wrong direction of an effect,
  calling a rejected hypothesis "inconclusive");
- a comparison of numbers between setups that the FACTS show are not comparable (e.g. different training-set
  sizes) without saying so;
- a vague description where the FACTS give a concrete value that this section should report;
- content that the section instructions assign to ANOTHER section.
Do not flag style, and do not flag reasonable academic phrasing of facts that are present.

Answer ONLY with JSON: {"issues": [{"quote": "short exact quote from the text", "problem": "...",
"fix": "concrete instruction"}]}  (an empty list if the section is fine)."""


def llm_problems(text: str, section: Section, ctx: Context) -> list[str]:
    user = f"SECTION INSTRUCTIONS:\n{section.instructions}\n\nFACTS:\n{section.facts}\n\nTEXT TO CHECK:\n{text}"
    try:
        result = llm_json(ctx.check_client, ctx.check_model, CLAIM_CHECK_PROMPT, user, max_tokens=2500, effort="low")
    except RuntimeError as e:
        print(f"    (inhoudscontrole van {section.key} mislukt: {e}; enkel deterministische controles)")
        return []
    return [f"\"{i.get('quote', '')}\": {i.get('problem', '')} Fix: {i.get('fix', '')}"
            for i in result.get("issues") or [] if isinstance(i, dict)]


# ---------------------------------------------------------
# Schrijven + controleren + herstellen
# ---------------------------------------------------------

SECTION_SYSTEM_PROMPT = """You write ONE section of a master's thesis in formal academic English, for a reader
who is an engineering professor. You write only from the FACTS you are given.

Rules:
- Use concrete values from the FACTS (sizes, parameters, numbers of seeds, test names, p-values) instead of
  vague wording. Never invent details, tools, datasets, numbers or reasons; never compute new numbers.
- Report each number the way it appears in the FACTS (you may round, or write a proportion as a percentage).
- Do not mention "facts", "the provided information" or the writing process.
- Varied, precise sentences; no filler, no rhetorical questions, no lists of bullet points unless asked.
- Output only the Markdown body of this section, WITHOUT the heading.
{style}"""


def _write(section: Section, ctx: Context, feedback: list[str] | None = None, previous: str | None = None) -> str:
    target = f"Length: {section.min_words}-{section.max_words} words of running text."
    cite_rule = ("You may cite ONLY the papers listed in the facts, exactly in the form given there."
                 if section.allowed_citations else "Do not cite any literature in this section.")
    user = (f"SECTION: {section.heading or section.key}\n\nINSTRUCTIONS:\n{section.instructions}\n{target}\n"
            f"{cite_rule}\n" + ("Include a Markdown table.\n" if section.require_table else "")
            + f"\nFACTS:\n{section.facts}")
    if feedback:
        user += ("\n\nYOUR PREVIOUS VERSION:\n" + (previous or "") +
                 "\n\nIT HAD THESE PROBLEMS -- rewrite the section so that all of them are solved, keeping what was "
                 "correct:\n" + "\n".join(f"- {p}" for p in feedback))
    max_tokens = int(section.max_words * 2.2) + 400
    text = llm_text(ctx.client, ctx.writer_model, SECTION_SYSTEM_PROMPT.format(style=ctx.style), user,
                    max_tokens=max_tokens)
    # Een kop die het model toch zelf schreef, weghalen (de kop wordt hieronder vast toegevoegd).
    lines = text.strip().splitlines()
    if lines and lines[0].lstrip().startswith("#"):
        text = "\n".join(lines[1:]).strip()
    return text


def write_checked_section(section: Section, ctx: Context) -> str:
    """Schrijft de sectie, controleert ze en herstelt tot MAX_REPAIR_ROUNDS keer. Geeft de Markdown met kop."""
    best_text, best_problems = None, None
    text, problems = None, None
    for round_ in range(MAX_REPAIR_ROUNDS + 1):
        text = _write(section, ctx, feedback=problems, previous=text)
        det = deterministic_problems(text, section, ctx)
        # De (duurdere) LLM-controle pas als de deterministische in orde is, of in de laatste ronde.
        sem = llm_problems(text, section, ctx) if (not det or round_ == MAX_REPAIR_ROUNDS) else []
        problems = det + sem
        if best_problems is None or len(problems) < len(best_problems):
            best_text, best_problems = text, problems
        ctx.log.append({"section": section.key, "round": round_, "words": word_count(text),
                        "deterministic_problems": det, "content_problems": sem})
        if not problems:
            break
    ctx.log.append({"section": section.key, "final": True, "words": word_count(best_text),
                    "rounds": round_ + 1, "problems": best_problems})
    if best_problems:
        print(f"    {section.key}: {len(best_problems)} probleem/problemen bleven over na {MAX_REPAIR_ROUNDS} herstelrondes")
    return (f"{section.heading}\n\n{best_text}" if section.heading else best_text).strip()


def write_sections_parallel(sections: list[Section], ctx: Context, workers: int = 6) -> dict:
    """Secties zijn onafhankelijk (elk krijgt zijn eigen feiten en weet wat de andere doen) -> parallel."""
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {s.key: pool.submit(write_checked_section, s, ctx) for s in sections}
        return {k: f.result() for k, f in futures.items()}


def summarize_log(log: list[dict]) -> dict:
    """Kerncijfers van de schrijfcontroles, voor het run-verslag en de testbank."""
    final = {e["section"]: e for e in log if e.get("final")}
    first = {e["section"]: e for e in log if e.get("round") == 0}
    return {
        "sections": len(final),
        "repair_rounds_total": sum(e["rounds"] - 1 for e in final.values()),
        "sections_with_problems_before_repair": sum(1 for e in first.values()
                                                    if e["deterministic_problems"] or e["content_problems"]),
        "sections_with_remaining_problems": sorted(k for k, e in final.items() if e["problems"]),
        "remaining_problems": {k: e["problems"] for k, e in final.items() if e["problems"]},
        "words_per_section": {k: e["words"] for k, e in final.items()},
    }
