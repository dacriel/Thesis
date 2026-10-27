import os
import re
import sys
import json
import time
from datetime import datetime
from dotenv import load_dotenv

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402
import paths  # noqa: E402
from formulate_hypothesis import load_literature_text  # hergebruikt, zelfde bronlogica

load_dotenv()

# Zie llm_providers.py: welke provider/model de "research_programme"-stap
# gebruikt, staat daar centraal ingesteld.
client, MODEL = get_client_and_model("research_programme")

# ---------------------------------------------------------
# STAP 0 (uitgebreid): i.p.v. ÉÉN hypothese, een klein ONDERZOEKSPROGRAMMA --
# één overkoepelende onderzoeksvraag, uitgewerkt in N SAMENHANGENDE
# deelhypotheses die elk een ANDER facet van diezelfde vraag onderzoeken.
# ---------------------------------------------------------
# Waarom dit bestaat (i.p.v. gewoon N keer formulate_hypothesis() aanroepen):
# losse, onafhankelijke aanroepen zouden N ONGERELATEERDE hypotheses kunnen
# opleveren die toevallig hetzelfde brede onderwerp delen -- dan wordt de
# uiteindelijke thesis N losse, niet-verbonden mini-experimenten i.p.v. één
# samenhangend onderzoek. Door alle deelhypotheses in ÉÉN aanroep te laten
# ontstaan, kan het model ze bewust op elkaar afstemmen (bv. dezelfde aanpak
# op een andere schaal/conditie/metriek testen), en moet het expliciet
# verantwoorden hoe elke deelhypothese zich tot de andere verhoudt --
# dat verband wordt later letterlijk hergebruikt in Introduction/Discussion
# (zie thesis_writing/write_thesis_chapters.py) om de samenhang te bewaken.
#
# VRIJHEID IN VORM (toegevoegd 8 september 2026, na expliciete feedback van de
# student: "het hoeven niet per se aparte experimenten te zijn, het kan ook een
# groter experiment zijn... anders gaat alles dezelfde vorm aannemen"):
# [Sinds 26 okt 2026 vervangen door het ADAPTIEVE programma: het model plant altijd PRECIES
# max_hypotheses deelhypotheses in volgorde van prioriteit, en de onderzoeksdirecteur
# (research_director.py) beslist na elk experiment hoeveel daarvan effectief uitgevoerd
# worden -- de vrijheid in vorm zit nu daar. Oorspronkelijke toelichting:]
# "max_hypotheses" is een BOVENGRENS, geen verplicht aantal. Het model kiest
# zelf hoeveel deelhypotheses het formuleert (1 tot max_hypotheses) op basis
# van wat het onderwerp ECHT vraagt. Eén enkele, rijkere deelhypothese die via
# één groter, meer-conditie experiment getoetst wordt (zie de "RIJKDOM"-eis in
# design_experiment.py -- meerdere condities/schaalgroottes/trials binnen ÉÉN
# experiment) is een even geldige uitkomst als 3 apart uitgevoerde
# deelexperimenten. Dit voorkomt dat elke thesis er kunstmatig hetzelfde uitziet
# ongeacht onderwerp/hypothese.

PROGRAMME_SYSTEM_PROMPT = """Je bent een onderzoeksmethodoloog die een onderzoeks-
programma opzet rond een breed CS-onderzoeksonderwerp: één overkoepelende
onderzoeksvraag, uitgewerkt in deelhypotheses.

BELANGRIJK — DIT IS EEN PLAN, GEEN VERPLICHTE LIJST (sinds 26 okt 2026): formuleer
PRECIES {max_hypotheses} deelhypotheses, GERANGSCHIKT VAN HOOGSTE NAAR LAAGSTE PRIORITEIT.
De experimenten worden NA ELKAAR uitgevoerd, en na elk experiment beslist een aparte
onderzoeksdirecteur op basis van de resultaten of er gestopt wordt, de volgende geplande
hypothese volgt, of die vervangen wordt door een vervolghypothese. Vaak wordt dus niet het
hele plan uitgevoerd. Daarom:
- Deelhypothese 1 is de STERKSTE en belangrijkste: ze moet op zichzelf al een zinvol,
  rijk antwoord op de overkoepelende vraag kunnen geven (bv. een methode systematisch
  getoetst over meerdere condities/schaalgroottes binnen één groter experiment).
- De volgende deelhypotheses bouwen voort op de eerste en zijn zinvolle VERVOLGSTAPPEN
  (een ander facet, een andere schaal, een concurrerende methode, ...), in de volgorde
  waarin je ze zou uitvoeren.

GEDEELD PROTOCOL: de experimenten bouwen op ÉÉN basisopzet (dezelfde dataset en subsetgrootte, hetzelfde
model, dezelfde trainingsprocedure en statistiek). Het eerste experiment legt die opzet vast; latere
experimenten hergebruiken ze en variëren enkel de factor die hun hypothese onderzoekt. Formuleer de
deelhypotheses daarom zo dat elk één factor t.o.v. die basisopzet verandert, zodat hun resultaten
rechtstreeks vergelijkbaar zijn.

De deelhypotheses vormen GEEN verzameling van LOSSE, ONGERELATEERDE experimenten die
toevallig hetzelfde onderwerp delen. Ze moeten expliciet met elkaar te maken hebben,
zodat een latere discussie ze zinvol kan vergelijken en verbinden. Denk aan patronen zoals:
- dezelfde aanpak/methode testen op verschillende schaalgroottes, condities, of
  datasets, om te zien of een effect standhoudt;
- dezelfde onderzoeksvraag benaderen met verschillende, concurrerende methodes;
- een aanpak testen op verschillende deelaspecten van hetzelfde probleem (bv.
  snelheid ÉN nauwkeurigheid, of twee verschillende componenten van eenzelfde
  systeem);
- een hoofdbevinding uit de literatuur op één front bevestigen, en op een
  aanpalend front nuanceren/uitdagen.

Je krijgt het brede onderzoeksonderwerp en, indien beschikbaar, de bijhorende
literatuurstudie.

Voor elke deelhypothese gelden dezelfde eisen als voor een losse hypothese:
- Een SPECIFIEKE, falsifieerbare bewering, geen vage onderzoeksvraag.
- OPERATIONALISEERBAAR: noem de te meten grootheid (metriek) en de vergelijking, zodat
  duidelijk is wat als bevestiging of verwerping telt, niet enkel "X verbetert Y".
- Toetsbaar op CPU-schaal: het beweerde effect moet ook bij een realistisch op CPU
  uitvoerbaar experiment kunnen optreden en meetbaar zijn (een effect dat pas bij zeer
  grote modellen of datasets verschijnt is hier NIET toetsbaar).
- Beperkt genoeg om binnen een volledig geautomatiseerd experiment
  getoetst te kunnen worden: haalbaar op een gewone CPU-machine (2 kernen, geen
  GPU, geen vaste tijdslimiet), geen mens, geen fysieke hardware. Gaat het onderwerp over hardware
  (microcontroller, edge-GPU, telefoon)? Formuleer de hypothese dan over MEETBARE
  proxies zoals modelgrootte, aantal parameters, MACs/FLOPs of CPU-latency, niet
  over een echt toestel of echte energiemeting: die zijn hier niet te meten.
- Waar mogelijk EXPLICIET gegrond in een concrete bevinding uit de
  literatuurstudie (met "Citeer als"-verwijzing) — niet elke deelhypothese hoeft
  dit, maar minstens één zou het moeten zijn als er literatuur beschikbaar is.

BRONNEN WEGEN — je krijgt naast de literatuurstudie een BEWIJSTABEL met per paper of het
peer reviewed is, hoe vaak het geciteerd wordt, of de volledige tekst gelezen werd, en of de
extractie BETROUWBAAR is ("reliable": een automatische controle vond geen onopgeloste fouten).
- Steun een deelhypothese ENKEL op papers met "reliable": true. Een paper met "reliable": false
  mag je NIET citeren in "literature_papers_cited" en er geen hypothese op bouwen, ook al
  staat het in de literatuurstudie.
- Geef de voorkeur aan peer-reviewed en vaker geciteerde papers. Bouw een deelhypothese niet op
  één enkel niet-peer-reviewed preprint als er een sterkere bron voor hetzelfde punt is.
- Citeer in "literature_papers_cited" EXACT de "cite_as"-tekst uit de bewijstabel (bv.
  "(Sun et al., 2023)"); dit wordt automatisch gecontroleerd.
- Is er geen enkel betrouwbaar paper, formuleer dan op basis van algemene domeinkennis en zet
  "based_on_literature" op false.

BELANGRIJKE REGELS:
- Verzin GEEN specifieke bevindingen, cijfers, of paper-namen uit de literatuur
  die niet letterlijk in de gegeven tekst staan.
- "relation_to_other_hypotheses" is VERPLICHT en moet CONCREET zijn: leg exact uit
  hoe deze deelhypothese zich verhoudt tot de andere (bv. "test dezelfde optimalisatie
  als hypothese 1, maar nu op de nauwkeurigheid i.p.v. de snelheid"). "Ze gaan allebei
  over onderwerp X" is NIET voldoende.
- "programme_rationale" legt uit waarom deze deelhypotheses, in DEZE volgorde, SAMEN een
  zinvol, coherent plan vormen voor de overkoepelende vraag.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst of markdown-codeblok,
in dit exacte formaat:
{{
  "topic": "...",
  "overarching_question": "...",
  "programme_rationale": "...",
  "hypotheses": [
    {{
      "hypothesis": "...",
      "rationale_for_hypothesis": "...",
      "based_on_literature": true/false,
      "literature_papers_cited": ["...", "..."],
      "relation_to_other_hypotheses": "..."
    }},
    ... (PRECIES {max_hypotheses} stuks, van hoogste naar laagste prioriteit)
  ]
}}
"""

def find_evidence_table(topic: str, folder: str = paths.CHAPTERS) -> str | None:
    """Nieuwste bewijstabel (<hoofdstuk>_evidence.json) voor dit onderwerp, of None (runs van vóór
    26 okt 2026 of geen literatuurstudie)."""
    import glob
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    files = glob.glob(os.path.join(folder, f"{safe_topic}_*_evidence.json"))
    return max(files, key=os.path.getmtime) if files else None


def _format_evidence_table(table: list[dict]) -> str:
    rows = []
    for e in table:
        numbers = "; ".join(f"{k.get('metric')}: {k.get('value')} ({k.get('condition', '')})"
                            for k in (e.get("key_numbers") or [])[:5])
        rows.append(
            f"- cite_as: {e['cite_as']} | \"{e['title']}\" | reliable: {str(e['reliable']).lower()} | "
            f"peer_reviewed: {str(e['peer_reviewed']).lower()}"
            + (f" ({e['venue']})" if e.get("venue") else "")
            + f" | citations: {e.get('cited_by_count') if e.get('cited_by_count') is not None else 'unknown'}"
            + f" | full_text_read: {str(e.get('full_text_read')).lower()}"
            + (f"\n  key numbers: {numbers}" if numbers else "")
            + (f"\n  UNRESOLVED ISSUES (do not rely on): {e['unresolved_issues']}" if e.get("unresolved_issues") else ""))
    return "\n".join(rows)


def _norm_cite(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower().replace("et al", ""))


def check_citations_against_evidence(programme: dict, table: list[dict]) -> list[str]:
    """Deterministische controle: elk geciteerd paper moet in de bewijstabel staan EN betrouwbaar zijn.
    Geeft een lijst problemen (leeg = in orde)."""
    reliable = {_norm_cite(e["cite_as"]) for e in table if e["reliable"]}
    known = {_norm_cite(e["cite_as"]) for e in table}
    problems = []
    for i, h in enumerate(programme["hypotheses"], start=1):
        cited = [c for c in (h.get("literature_papers_cited") or []) if str(c).strip()]
        if h.get("based_on_literature") and not cited:
            problems.append(f"deelhypothese {i} heeft based_on_literature=true maar citeert geen enkel paper")
        for c in cited:
            n = _norm_cite(str(c))
            if n not in known:
                problems.append(f"deelhypothese {i} citeert {c!r}, dat niet (exact) in de bewijstabel staat")
            elif n not in reliable:
                problems.append(f"deelhypothese {i} citeert {c!r}, een paper met reliable=false")
    return problems


def _drop_invalid_citations(programme: dict, table: list[dict]):
    """Schrapt citaties die niet naar een betrouwbaar paper in de bewijstabel verwijzen. Blijft er
    voor een deelhypothese niets over, dan steunt ze niet (meer) op literatuur."""
    reliable = {_norm_cite(e["cite_as"]) for e in table if e["reliable"]}
    for h in programme["hypotheses"]:
        h["literature_papers_cited"] = [c for c in (h.get("literature_papers_cited") or [])
                                        if _norm_cite(str(c)) in reliable]
        if not h["literature_papers_cited"]:
            h["based_on_literature"] = False


PROGRAMME_REQUIRED_KEYS = ["topic", "overarching_question", "programme_rationale", "hypotheses"]
HYPOTHESIS_ENTRY_KEYS = [
    "hypothesis", "rationale_for_hypothesis", "based_on_literature",
    "literature_papers_cited", "relation_to_other_hypotheses",
]


def formulate_research_programme(topic: str, max_hypotheses: int = 3, model: str = MODEL,
                                  max_retries: int = 2) -> dict:
    literature_text, literature_path = load_literature_text(topic)
    evidence_path = find_evidence_table(topic) if literature_text else None
    evidence = None
    if evidence_path:
        with open(evidence_path, encoding="utf-8") as f:
            evidence = json.load(f)

    if literature_text and evidence:
        n_reliable = sum(e["reliable"] for e in evidence)
        context_block = f"""

BEWIJSTABEL ({len(evidence)} papers, waarvan {n_reliable} betrouwbaar -- enkel die mag je citeren):
{_format_evidence_table(evidence)}

LITERATUURSTUDIE voor dit onderwerp (context; citeer enkel papers die in de bewijstabel betrouwbaar zijn):
{literature_text}"""
    elif literature_text:
        context_block = f"""

LITERATUURSTUDIE voor dit onderwerp (gebruik dit als basis voor de hypotheses):
{literature_text}"""
    else:
        context_block = """

Er is GEEN literatuurstudie beschikbaar voor dit onderwerp. Formuleer de
deelhypotheses op basis van algemene domeinkennis, en zet "based_on_literature"
op false met een lege "literature_papers_cited"-lijst voor elke deelhypothese."""

    system_prompt = PROGRAMME_SYSTEM_PROMPT.format(max_hypotheses=max_hypotheses)
    user_prompt = f"""Onderzoeksonderwerp: {topic}{context_block}

Werk een onderzoeksprogramma uit met PRECIES {max_hypotheses} deelhypotheses, gerangschikt
van hoogste naar laagste prioriteit — volgens de instructies uit de systeemprompt. De eerste
moet op zichzelf al een rijk, zinvol experiment opleveren; de volgende zijn het plan voor
eventuele vervolgexperimenten."""

    feedback = ""  # gevuld als de citatiecontrole een vorige poging afkeurde
    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=3000 + attempt * 1500,  # DeepSeek is breedspraakiger in JSON dan GPT-4o (empirisch, 22 sep)
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt + feedback},
                ],
            )
            result = json.loads(response.choices[0].message.content)

            missing = [k for k in PROGRAMME_REQUIRED_KEYS if k not in result]
            if missing:
                raise ValueError(f"Ontbrekende velden in programma-output: {missing}")
            if len(result["hypotheses"]) > max_hypotheses:
                result["hypotheses"] = result["hypotheses"][:max_hypotheses]  # hoogste prioriteit eerst
            if len(result["hypotheses"]) < max_hypotheses and attempt < max_retries:
                raise ValueError(
                    f"Verwacht precies {max_hypotheses} deelhypotheses (een plan), kreeg er "
                    f"{len(result['hypotheses'])}"
                )
            if not result["hypotheses"]:
                raise ValueError("Geen enkele deelhypothese in het programma")
            for i, h in enumerate(result["hypotheses"]):
                missing_h = [k for k in HYPOTHESIS_ENTRY_KEYS if k not in h]
                if missing_h:
                    raise ValueError(f"Deelhypothese {i + 1}: ontbrekende velden {missing_h}")

            citation_problems = check_citations_against_evidence(result, evidence) if evidence else []
            if citation_problems and attempt < max_retries:
                feedback = ("\n\nEEN VORIGE POGING WERD AUTOMATISCH AFGEKEURD omdat ze bronnen citeerde die "
                            "niet (betrouwbaar) in de bewijstabel staan:\n- " + "\n- ".join(citation_problems)
                            + "\nCiteer enkel papers met reliable: true, met exact hun cite_as.")
                raise ValueError(f"citatiecontrole: {citation_problems}")
            if citation_problems:
                # Laatste poging: het programma is blokkerend voor de hele run, dus niet laten falen op
                # citaties -- wel de ongeldige citaties schrappen en dat zichtbaar registreren.
                _drop_invalid_citations(result, evidence)
            result["topic"] = topic
            result["literature_source_path"] = literature_path
            result["evidence_table_path"] = evidence_path
            result["citation_check"] = {"problems": citation_problems, "invalid_citations_removed": bool(citation_problems)}
            return result
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Onderzoeksprogramma-generatie poging {attempt + 1} mislukt ({e}), "
                      f"probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(
                    f"Kon geen geldig onderzoeksprogramma genereren na {max_retries + 1} pogingen: {e}"
                )


# ---------------------------------------------------------
# Opslaan + weergeven
# ---------------------------------------------------------

def save_research_programme(programme: dict, folder: str = paths.RESEARCH_DESIGN) -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = programme["topic"].replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_programme_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(programme, f, indent=2, ensure_ascii=False)

    print(f"Onderzoeksprogramma opgeslagen in: {filename}")
    return filename


def print_programme_summary(programme: dict):
    print(f"Onderwerp: {programme['topic']}")
    print(f"Overkoepelende onderzoeksvraag: {programme['overarching_question']}")
    print(f"Programma-rationale: {programme['programme_rationale']}")
    print(f"\n{len(programme['hypotheses'])} deelhypotheses:")
    for i, h in enumerate(programme["hypotheses"], start=1):
        print(f"\n  {i}. {h['hypothesis']}")
        print(f"     Gebaseerd op literatuur: {'ja' if h['based_on_literature'] else 'nee'}")
        print(f"     Verband met de andere: {h['relation_to_other_hypotheses']}")


# ---------------------------------------------------------
# Test
# ---------------------------------------------------------

if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "graph coloring algorithm optimization"

    programme = formulate_research_programme(topic, max_hypotheses=3)
    print_programme_summary(programme)
    save_research_programme(programme)
