"""
Agent-uitvoering van een experiment: een model werkt interactief in de Docker-sandbox, in plaats
van "genereer 1 script, draai, herstel blind".

Waarom: de metingen (4 okt 2026, 109 rondes) toonden dat 1 blind script van ~10 stappen met enkel
een foutmelding als feedback structureel faalt -- 75% van de rondes crasht, en wat wel draait
scoort bijna nooit 'volledig' omdat het model bij moeilijkheden stilletjes een placeholder
schrijft. Een interactief werkend model ziet wat er echt gebeurt, past aan en controleert zijn werk.

Er is GEEN vaste tijdslimiet op een run (op vraag van de student: het experiment is het
belangrijkste deel van de thesis en mag lang duren). Het model bewaakt zelf of iets nog vordert of
hangt, en stopt het dan. Daarvoor krijgt het vier tools:
  run_python(code)   verkennende run (persistente /work-map tussen runs)
  submit_final(code) de OFFICIELE eindrun: vers en zelfstandig, moet /app/output.json schrijven
  check_job()        wacht even en toont status: duur, tijd sinds laatste output, CPU/geheugen, stdout
  kill_job()         stopt de lopende run
Er loopt altijd hoogstens één run tegelijk. Na een geslaagde eindrun moet het model elke specstap
zelf nalopen en indien nodig opnieuw indienen. Interpretatie en kwaliteitspoort blijven ongewijzigd:
de agent levert hetzelfde uitvoeringsrapport af als vroeger.

Enige grenzen die overblijven zijn aantallen tool-aanroepen/indieningen (MAX_*): een vangnet tegen
een model dat in een lus blijft hangen en tegen onbeperkte API-kosten, geen limiet op rekentijd.
"""
import json
import os
import shutil
import sys
import time
import uuid
from datetime import datetime
from pathlib import Path

THESIS_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(THESIS_ROOT / "execution"))
sys.path.insert(0, str(THESIS_ROOT / "sandbox"))
sys.path.insert(0, str(THESIS_ROOT))

import execute_experiment as ee  # noqa: E402
from sandbox_runner import SandboxJob, RUNS_DIR  # noqa: E402
from resolve_dataset import needs_external_dataset, find_real_dataset_file  # noqa: E402
from convergence import (AGENT_FEEDBACK as CONV_AGENT_FEEDBACK, MISSING_FEEDBACK as CONV_MISSING_FEEDBACK,  # noqa: E402
                         convergence_problems, trains_iteratively)

# Vangnetten (aantallen, geen tijd); overschrijfbaar via omgevingsvariabelen.
MAX_EXPLORE_CALLS = int(os.getenv("AGENT_MAX_EXPLORE_CALLS", "60"))
MAX_SUBMITS = int(os.getenv("AGENT_MAX_SUBMITS", "6"))
MAX_TOTAL_CALLS = int(os.getenv("AGENT_MAX_TOTAL_CALLS", "600"))   # incl. check_job-aanroepen
# Een wachtbeurt (wait_s) blokkeert maximaal zo lang; dat is geen limiet op de run zelf.
DEFAULT_WAIT, MAX_WAIT = 120, 900

# De eisen aan het script komen uit de code-generatieprompt; alleen de kop en het laatste
# "antwoord enkel met code"-stuk (voor het one-shot-model) vallen af.
_RULES = ee.CODE_GENERATION_SYSTEM_PROMPT.split("Antwoord UITSLUITEND met de volledige Python-code")[0]
_RULES = _RULES[_RULES.index("BELANGRIJKE EISEN"):]

AGENT_SYSTEM_PROMPT = f"""Je bent een zelfstandige onderzoeksingenieur. Je implementeert en voert een
experiment uit dat in een SPECIFICATIE staat, in een Docker-sandbox (2 CPU-kernen, 2 GB RAM, geen
GPU) die je via tools bedient. Er is geen mens om vragen aan te stellen: los alles zelf op.

ER IS GEEN VASTE TIJDSLIMIET. Een experiment mag zo lang duren als nodig is; JIJ schat in wat haalbaar
is en JIJ bewaakt dat het niet blijft hangen of foutloopt. Je tools:
- run_python(code, wait_s): start een VERKENNENDE run. Elke run is een verse container, maar bestanden
  in /work blijven bewaard tussen runs (cache daar data of tussenresultaten). /app/output.json is hier
  niet nodig. Gebruik dit om data te inspecteren, de tijd per stap op een kleine subset te meten en
  deelstappen te testen voor je ze in het eindscript zet.
- submit_final(code, wait_s): start de OFFICIELE eindrun. Het script moet VOLLEDIG ZELFSTANDIG zijn (geen
  /work, geen variabelen uit eerdere runs) en /app/output.json (+ /app/plot.png) schrijven.
- check_job(wait_s): wacht nog eens wait_s seconden op de lopende run en toont de status: duur, seconden
  sinds de laatste output, CPU/geheugen, laatste stdout. Zo beoordeel je of er voortgang is.
- kill_job(): stopt de lopende run (bv. bij een oneindige lus, een hangende download of een run die veel
  langer duurt dan je schatting zonder voortgang te tonen).
wait_s is enkel hoe lang DEZE aanroep op de run wacht (standaard {DEFAULT_WAIT}, max {MAX_WAIT}); de run zelf
loopt gewoon door. Is hij nog bezig, dan krijg je de status en roep je check_job aan. Er loopt hoogstens
één run tegelijk: start geen nieuwe voor je de vorige hebt laten afronden of gestopt. Je hebt hoogstens
{MAX_SUBMITS} eindindieningen en {MAX_EXPLORE_CALLS} verkenningen (vangnet; ze tellen apart, de zelfcontrole
na een geslaagde eindrun blijft dus altijd mogelijk).

WERKWIJZE
1. Lees de specificatie en bepaal per stap wat 'echt geïmplementeerd' betekent.
2. Verken: INSPECTEER EERST de data (regel 11), dan een mini-versie van model/training en een tijdsmeting.
3. Schrijf het eindscript volgens de regels hieronder, met regelmatige voortgangsprints, en dien in.
   Kies instellingen die de specificatie niet vastlegt (epochs, learning rate, modelgrootte, aantal
   herhalingen, ...) zó dat het experiment wetenschappelijke meerwaarde heeft (zie hieronder), niet
   zó dat het snel klaar is. Meld ze onder "experiment" in output.json.
4. Volg de eindrun met check_job. Hangt hij (geen output, ~0% CPU) of loopt hij zinloos? Stop hem met
   kill_job, herstel de oorzaak en dien opnieuw in. Loopt hij gewoon lang maar vordert hij? Laat hem draaien.
5. Faalt de eindrun: herstel de OORZAAK (lees de foutcontext); schrap geen specstap om de fout te ontwijken.
6. Na een geslaagde eindrun controleer je ELKE specstap tegen je code en de output, EN of de uitkomst
   wetenschappelijk iets betekent (zie WETENSCHAPPELIJKE MEERWAARDE). Ontbreekt er iets, of is
   het een placeholder/vereenvoudiging die niet echt nodig was: verbeter en dien opnieuw in. Klopt alles:
   antwoord met een korte tekst (zonder tool-aanroep) die eindigt op het woord KLAAR. Noem daarin ook eerlijk
   elke afwijking van de specificatie.

EFFICIËNT WERKEN (richtlijn, geen harde limiet): mik op een eindrun van ongeveer een uur of minder en
op verkenningen van hooguit enkele minuten. Verken met een MINI-versie (1 seed, 1-2 epochs, kleine subset)
en schaal pas op als die klopt. Haal tijd uit efficiëntie voor je iets schrapt: decodeer een dataset
EENMALIG naar tensors (niet per epoch of per run opnieuw uit PIL/parquet), cache in /work tijdens
verkenningen (het eindscript doet het zelf eenmalig bovenaan), evalueer per epoch op de validatieset en op
de test-set pas aan het einde, gebruik early stopping (patience minstens 5 epochs of 10 % van het plafond)
met een epoch-plafond dat RUIM genoeg is om zelden bereikt te worden, en zet `torch.set_num_threads(2)`. Tijd
besparen gebeurt NOOIT door het epoch-plafond te verlagen: een model dat nog leert wanneer de training stopt,
maakt elke vergelijking waardeloos (zie de convergentiecontrole hieronder). Dreigt de run veel te lang te duren,
verminder dan het aantal condities, de datasetgrootte of de modelgrootte binnen wat de specificatie toelaat,
niet de convergentie of de spec-stappen, en meld het in "deviations". Schrap nooit stilletjes.

WETENSCHAPPELIJKE MEERWAARDE
Het doel is een experiment dat de hypothese echt kan toetsen, niet een experiment dat enkel de stappen
afvinkt. Rekentijd is geen reden om kleiner of oppervlakkiger te werken: er is geen tijdslimiet, dus kies de
instellingen waarbij de uitkomst iets zegt. Concreet:
- De modellen moeten echt geleerd hebben. Een baseline die nauwelijks boven kansniveau scoort, of een loss die
  amper daalt, maakt elke vergelijking waardeloos (een techniek kan pas iets bijdragen aan een model dat de
  taak al grotendeels aankan). Train tot de loss/validatieprestatie een plateau bereikt of de baseline een
  redelijk niveau haalt, niet een vast klein aantal epochs. Controleer dat in je verkenningen.
- Een nul- of negatief resultaat is pas zinvol als je kunt uitsluiten dat het aan de opzet ligt (te weinig
  training, een bug, een te kleine of te ruisige meting). Onderzoek dat voor je indient en schaal op als dat
  nodig is, binnen wat de specificatie toestaat.
- Meet genoeg herhalingen (seeds, folds) en rapporteer gemiddelde én spreiding. Bij meerdere
  vergelijkingen met dezelfde baseline: pas de correctie uit de specificatie toe (anders Holm).
- Bouw sanity checks in en schrijf ze onder "sanity_checks" in output.json, elk als object met een expliciet
  veld "passes": true/false (dat wordt automatisch gelezen; andere velden zijn toelichting), bv. baseline- versus kansniveau,
  trainings- versus testprestatie, of de loss echt gedaald is.
- Traint het experiment modellen over epochs, schrijf dan ook "training_convergence" in output.json: per conditie
  (mag genest, bv. per datagrootte) {{"max_epochs": <plafond>, "patience": <early-stopping-patience>,
  "best_epochs": [<beste validatie-epoch van elke run, 1-gebaseerd>]}}. Dit wordt automatisch gecontroleerd: valt bij
  meer dan 30 % van de runs van een conditie de beste epoch in de laatste max(patience, 10 % van het plafond, 2)
  epochs, dan kon early stopping nooit afgaan, leerde het model mogelijk nog en is de meting ONGELDIG. Controleer dit al in je
  verkenning (train de baseline één keer met een ruim plafond en kijk waar de beste epoch valt).
- Wees eerlijk over wat het resultaat wel en niet zegt, ook in "warnings".

{_RULES}"""

_WAIT_PROP = {"type": "integer", "description": f"Hoeveel seconden deze aanroep op de run wacht (standaard {DEFAULT_WAIT}, max {MAX_WAIT}); geen limiet op de run zelf"}
TOOL_DEFS = [
    {"name": "run_python",
     "description": "Start een verkennende run in de sandbox (persistente map /work, /app/output.json niet vereist).",
     "parameters": {"type": "object", "properties": {
         "code": {"type": "string", "description": "Volledige Python-code van dit fragment"},
         "wait_s": _WAIT_PROP}, "required": ["code"]}},
    {"name": "submit_final",
     "description": "Start de officiële eindrun: zelfstandig script, moet /app/output.json schrijven.",
     "parameters": {"type": "object", "properties": {
         "code": {"type": "string", "description": "Volledig, zelfstandig eindscript"},
         "wait_s": _WAIT_PROP}, "required": ["code"]}},
    {"name": "check_job",
     "description": "Wacht nog wait_s seconden op de lopende run en toon de status (duur, tijd sinds laatste output, CPU/geheugen, stdout).",
     "parameters": {"type": "object", "properties": {"wait_s": _WAIT_PROP}}},
    {"name": "kill_job",
     "description": "Stop de lopende run (bv. bij een hangend of zinloos lopend script).",
     "parameters": {"type": "object", "properties": {}}},
]


def _resource_block(data_resource):
    if not data_resource:
        return ""
    return (f"\n\nGEVERIFIEERDE DATA-RESOURCE (suggestie van de omgeving: bevestigd bestaand en ophaalbaar; "
            f"inspecteer eerst of ze past bij de specificatie, gebruik dan EXACT deze URL):\n"
            f"- Dataset: {data_resource['dataset_id']}\n- Bestand: {data_resource['filename']}\n"
            f"- URL: {data_resource['url']}")


class _Session:
    """Toestand van één agent-uitvoering; verwerkt de tool-aanroepen en beheert de lopende run."""

    def __init__(self, allow_network, workdir):
        self.allow_network, self.workdir = allow_network, workdir
        self.attempts_log, self.trace = [], []
        self.tool_calls = self.submits = self.explores = 0
        self.best_success = None          # laatste geslaagde eindrun (resultaat-dict)
        self.last_final_error = None
        self.job: SandboxJob | None = None
        self.job_kind = self.job_code = None
        self.job_prep = None              # (executed_code, auto_fixes, line_offset)

    def over_budget(self) -> str | None:
        if self.tool_calls >= MAX_TOTAL_CALLS:
            return f"vangnet bereikt ({MAX_TOTAL_CALLS} tool-aanroepen)"
        return None

    def shutdown(self):
        if self.job is not None and self.job.poll() is None:
            self.job.kill()
        self.job = None

    # ---- tool-dispatch ----
    def handle(self, name: str, args: dict) -> str:
        self.tool_calls += 1
        wait = max(1, min(int(args.get("wait_s") or DEFAULT_WAIT), MAX_WAIT))
        if name == "run_python":
            return self._start("explore", args.get("code", ""), wait)
        if name == "submit_final":
            return self._start("final", args.get("code", ""), wait)
        if name == "check_job":
            if self.job is None:
                return "[GEEN LOPENDE RUN] Er loopt niets. Start er een met run_python of submit_final."
            return self._await(wait)
        if name == "kill_job":
            if self.job is None:
                return "[GEEN LOPENDE RUN] Er loopt niets."
            self.job.kill()
            return self._finish()
        return f"[FOUT] onbekende tool '{name}'"

    def _start(self, kind: str, code: str, wait: int) -> str:
        if self.job is not None:
            return (f"[GEWEIGERD] Er loopt nog een {self.job_kind}-run ({self.job.elapsed():.0f}s bezig). "
                    "Laat hem afronden met check_job of stop hem met kill_job, en start dan pas een nieuwe.")
        if kind == "explore":
            if self.explores >= MAX_EXPLORE_CALLS:
                return (f"[GEWEIGERD] je {MAX_EXPLORE_CALLS} verkenningen zijn op. Dien nu je beste eindscript in "
                        "(submit_final) of, als er al een geslaagde eindrun is, sluit af met KLAAR.")
            self.explores += 1
        else:
            if self.submits >= MAX_SUBMITS:
                return f"[GEWEIGERD] je {MAX_SUBMITS} indieningen zijn op. Sluit af met een korte tekst die eindigt op KLAAR."
            self.submits += 1

        prepared, fixes, offset, syntax_error = ee.prepare_code(code)
        if syntax_error:
            # niet draaien: meteen een mislukt resultaat zonder container
            res = {"success": False, "stdout": "", "stderr": f"[SYNTAXFOUT] {syntax_error}", "return_code": None,
                   "timed_out": False, "killed": False, "elapsed": 0.0, "run_dir": None}
            self.job_kind, self.job_code, self.job_prep = kind, code, (prepared, fixes, offset)
            return self._record(res)
        self.job = SandboxJob(prepared, allow_network=self.allow_network,
                              workdir=self.workdir if kind == "explore" else None)
        self.job_kind, self.job_code, self.job_prep = kind, code, (prepared, fixes, offset)
        return self._await(wait)

    def _await(self, wait: int) -> str:
        if self.job.wait(wait):
            return self._finish()
        return self._running_status()

    def _running_status(self) -> str:
        j = self.job
        out = ee._compact_stderr(j.stdout())
        err = ee._compact_stderr(j.stderr())
        txt = (f"[LOOPT NOG] {self.job_kind}-run, {j.elapsed():.0f}s bezig; laatste output {j.seconds_since_output():.0f}s geleden; "
               f"{j.resource_usage()}.\nSTDOUT (laatste regels):\n{ee._truncate(chr(10).join(out.splitlines()[-25:]), 2000, 'end') or '(nog niets)'}")
        if err.strip():
            txt += f"\nSTDERR (laatste regels):\n{ee._truncate(err, 700, 'end')}"
        return txt + "\nRoep check_job aan om verder te wachten, of kill_job om te stoppen."

    def _finish(self) -> str:
        res = self.job.result()
        self.job = None
        return self._record(res)

    def _record(self, res: dict) -> str:
        kind, code = self.job_kind, self.job_code
        prepared, fixes, offset = self.job_prep
        elapsed = res.get("elapsed", 0)
        if kind == "explore":
            self.trace.append({"kind": "explore", "code": code, "success": res["success"], "killed": res.get("killed", False),
                               "stdout_tail": (res.get("stdout") or "")[-1500:], "stderr_tail": (res.get("stderr") or "")[-800:],
                               "auto_fixes": fixes, "seconds": elapsed})
            return self._format(res, code, offset, final=False)

        result = ee.collect_result(res, code) if res["run_dir"] else {**res, "code": code, "output": None, "plot_path": None}
        self.attempts_log.append({
            "attempt": self.submits, "code": code, "executed_code": prepared if prepared != code else None,
            "auto_fixes": fixes, "success": result["success"], "stdout": result["stdout"], "stderr": result["stderr"],
            "timed_out": False, "killed": result.get("killed", False), "elapsed": elapsed, "output": result["output"],
        })
        self.trace.append({"kind": "submit_final", "success": result["success"], "killed": result.get("killed", False),
                           "auto_fixes": fixes, "seconds": elapsed})
        if result["success"]:
            self.best_success = result
            out = json.dumps(result["output"], ensure_ascii=False, indent=1)
            stdout_tail = ee._truncate("\n".join((result["stdout"] or "").strip().splitlines()[-25:]), 2000, "end")
            # Deterministische convergentiecontrole (convergence.py) VOOR de rechter: een ondergetraind experiment
            # nu al laten herstellen kost één eindrun, een kwaliteitsronde achteraf een volledige agent-lus.
            conv = convergence_problems(result["output"])
            conv_block = ""
            if conv:
                conv_block = "\n\n" + CONV_AGENT_FEEDBACK.format(problems="; ".join(conv))
            elif trains_iteratively(code) and not (result["output"] or {}).get("training_convergence"):
                conv_block = "\n\n" + CONV_MISSING_FEEDBACK
            self.trace.append({"kind": "convergence_check", "problems": conv, "missing_field": bool(conv_block and not conv)})
            return (f"[EINDRUN GESLAAGD in {elapsed:.0f}s]\noutput.json:\n{ee._truncate(out, 3500, 'start')}\n\n"
                    f"STDOUT (laatste regels):\n{stdout_tail}{conv_block}\n\n"
                    "CONTROLE (verplicht): loop nu ELKE stap van de specificatie na tegen je code en deze output. "
                    "Ontbreekt een stap, is iets een placeholder/vereenvoudiging die niet echt nodig was, of klopt "
                    "'deviations' niet? Verbeter en roep submit_final opnieuw aan. Klopt alles? Antwoord dan met een "
                    "korte tekst (geen tool-aanroep) die eindigt op KLAAR.")
        self.last_final_error = ee.build_error_context(result, raw_code=code, line_offset=offset)
        return self._format(result, code, offset, final=True)

    def _format(self, r, code, offset, final=False) -> str:
        elapsed = r.get("elapsed") or 0
        if r["success"]:
            out = "\n".join((r["stdout"] or "").strip().splitlines()[-40:])
            txt = f"[OK in {elapsed:.0f}s]\nSTDOUT (laatste regels):\n{ee._truncate(out, 3500, 'end')}"
            err = ee._compact_stderr(r.get("stderr") or "")
            if err.strip():
                txt += "\nSTDERR (waarschuwingen):\n" + ee._truncate(err, 800, "end")
            return txt
        ctx = ee.build_error_context(r, raw_code=code, line_offset=offset)
        tag = "EINDRUN MISLUKT" if final else "MISLUKT"
        return f"[{tag} na {elapsed:.0f}s]\n{ee._truncate(ctx, 4500, 'end')}{ee._targeted_hint(ctx)}"


# ---------------------------------------------------------
# De lus zelf: Responses-API (codex/gpt-5.x) of chat.completions-tools (gpt-4o e.d.)
# ---------------------------------------------------------

def _loop_responses(model, user_msg, session: _Session):
    tools = [{"type": "function", **t} for t in TOOL_DEFS]
    kw = dict(model=model, instructions=AGENT_SYSTEM_PROMPT, tools=tools, reasoning={"effort": "medium"},
              max_output_tokens=24000)
    resp = ee.client.responses.create(input=user_msg, **kw)
    nudges = 0
    while True:
        if getattr(resp, "status", None) == "incomplete":
            return f"[AFGEBROKEN] antwoord onvolledig: {getattr(resp, 'incomplete_details', None)}"
        calls = [it for it in resp.output if getattr(it, "type", None) == "function_call"]
        if not calls:
            if nudges < 3 and (session.job is not None or session.best_success is None):
                nudges += 1
                msg = ("Er loopt nog een run: gebruik check_job of kill_job." if session.job is not None else
                       "Er is nog GEEN geslaagde eindrun. Roep run_python of submit_final aan; tekst alleen levert niets op.")
                resp = ee.client.responses.create(previous_response_id=resp.id, input=msg, **kw)
                continue
            return resp.output_text or ""
        outputs = []
        for c in calls:
            try:
                args = json.loads(c.arguments or "{}")
            except json.JSONDecodeError:
                args = {}
            outputs.append({"type": "function_call_output", "call_id": c.call_id, "output": session.handle(c.name, args)})
        why = session.over_budget()
        if why:
            return f"[VANGNET] {why}"
        resp = ee.client.responses.create(previous_response_id=resp.id, input=outputs, **kw)


def _loop_chat(model, user_msg, session: _Session):
    tools = [{"type": "function", "function": t} for t in TOOL_DEFS]
    messages = [{"role": "system", "content": AGENT_SYSTEM_PROMPT}, {"role": "user", "content": user_msg}]
    nudges = 0
    while True:
        resp = ee.client.chat.completions.create(model=model, messages=messages, tools=tools,
                                                 max_completion_tokens=8000)
        msg = resp.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))
        if not msg.tool_calls:
            if nudges < 3 and (session.job is not None or session.best_success is None):
                nudges += 1
                messages.append({"role": "user", "content": (
                    "Er loopt nog een run: gebruik check_job of kill_job." if session.job is not None else
                    "Er is nog GEEN geslaagde eindrun. Roep run_python of submit_final aan.")})
                continue
            return msg.content or ""
        for tc in msg.tool_calls:
            try:
                args = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                args = {}
            messages.append({"role": "tool", "tool_call_id": tc.id, "content": session.handle(tc.function.name, args)})
        why = session.over_budget()
        if why:
            return f"[VANGNET] {why}"


def _reproducibility(model: str, pip_freeze: list[str] | None) -> dict:
    """Wat nodig is om een uitvoering te herhalen: model, code-versie, sandbox-image en exacte pakketversies."""
    import platform
    import subprocess

    def run(cmd):
        try:
            return subprocess.run(cmd, capture_output=True, text=True, timeout=30, cwd=str(THESIS_ROOT)).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            return ""
    return {
        "agent_model": model,
        "git_commit": run(["git", "rev-parse", "HEAD"]) or None,
        "git_dirty": bool(run(["git", "status", "--porcelain"])),
        "python_host": platform.python_version(),
        "sandbox_image_id": run(["docker", "image", "inspect", "research-sandbox", "--format", "{{.Id}}"]) or None,
        "sandbox_packages": pip_freeze,
        "note": ("LLM-aanroepen zijn niet deterministisch: dezelfde invoer geeft niet exact hetzelfde antwoord. "
                 "De seeds van het experiment zelf staan in de code (attempts_log) en in output.json."),
    }


def run_experiment_agentic(spec: dict, allow_network: bool = True, fidelity_feedback: str | None = None,
                           previous_code: str | None = None, model: str | None = None,
                           reference_code: str | None = None) -> dict:
    """Voert het experiment uit via de agent-lus en geeft het uitvoeringsrapport terug."""
    start_time = time.time()
    model = model or ee.MODEL
    print(f"[agent] Experiment-uitvoering starten voor: {spec['topic']} (model {model})")

    # De Hugging Face-zoekstap (resolve_dataset.py) staat standaard UIT: in 3 van 3 runs op de
    # data-augmentation-spec gaf ze dezelfde onbruikbare suggestie (een vogeldataset met 5 voorbeelden
    # per klasse), die de agent telkens terecht negeerde ten koste van tijd en tokens. De agent heeft
    # netwerk en zoekt/verifieert zelf een dataset (regel 11). Zet AGENT_DATASET_RESOLVER=1 om ze aan te zetten.
    data_resource = None
    if os.getenv("AGENT_DATASET_RESOLVER") == "1" and allow_network and needs_external_dataset(spec):
        print("[agent] Externe dataset nodig -- geverifieerd databestand zoeken op Hugging Face...")
        data_resource = find_real_dataset_file(spec)
        print(f"[agent] {'Gevonden: ' + data_resource['url'] if data_resource else 'geen geverifieerd bestand gevonden'}")

    fid_block = ""
    if fidelity_feedback:
        fid_block = (f"\n\nKWALITEITSFEEDBACK OP EEN VORIGE POGING:\n{fidelity_feedback}\nImplementeer deze keer ECHT "
                     "elke stap, vooral het onderdeel dat hierboven onvoldoende bleek.")
        if previous_code:
            fid_block += f"\n\nVORIGE VERSIE VAN HET SCRIPT (ter referentie):\n{ee._truncate(previous_code, ee.MAX_PREVIOUS_CODE_CHARS, 'start')}"
    ref_block = ""
    if reference_code and not previous_code:
        # Gedeeld protocol (27 okt 2026): de code van het referentie-experiment als vertrekpunt, zodat data,
        # model en training identiek blijven en de agent niet alles opnieuw hoeft te verkennen.
        ref_block = (f"\n\nREFERENTIECODE van experiment {spec.get('protocol_reference_experiment')} (geldige meting). "
                     "Hergebruik daaruit het laden en splitsen van de data, het model, de trainingslus (incl. early "
                     "stopping en het epoch-plafond), de seeds en de statistiek, zodat dit experiment vergelijkbaar "
                     "blijft; wijzig enkel wat de specificatie anders vraagt (zie ook 'protocol_changes'). Controleer "
                     "ook hier de convergentie.\n" + ee._truncate(reference_code, ee.MAX_PREVIOUS_CODE_CHARS, 'start'))
    user_msg = (f"Experiment-specificatie:\n{json.dumps(spec, ensure_ascii=False, indent=2)}"
                f"{_resource_block(data_resource)}{fid_block}{ref_block}\n\nStart met verkennen en lever een geslaagde eindrun af.")

    workdir = str(RUNS_DIR / f"agent_{uuid.uuid4().hex[:8]}")
    session = _Session(allow_network, workdir)
    final_message, error = "", None
    try:
        loop = _loop_responses if "codex" in model.lower() or model.lower().startswith(("gpt-5", "gpt-6", "o")) else _loop_chat
        final_message = loop(model, user_msg, session)
    except Exception as e:  # een crash van de agent-lus mag de pipeline niet laten crashen
        error = f"{type(e).__name__}: {e}"
        print(f"[agent] FOUT in de agent-lus: {error}")
    finally:
        session.shutdown()   # nooit een lopende container achterlaten
        shutil.rmtree(workdir, ignore_errors=True)

    success = session.best_success is not None
    duration = round(time.time() - start_time, 2)
    # Downstream (get_last_attempt) leest attempts_log[-1] als "de" uitgevoerde code. Mislukte een
    # herindiening NA een geslaagde run, dan zetten we de laatste geslaagde indiening achteraan, zodat
    # code, stdout en final_output bij elkaar horen. De volledige historiek staat in agent_trace.
    if success and not session.attempts_log[-1]["success"]:
        ok = [a for a in session.attempts_log if a["success"]][-1]
        session.attempts_log = [a for a in session.attempts_log if a is not ok] + [ok]
    report = {
        "topic": spec["topic"], "spec": spec, "executor": "agent", "max_attempts": MAX_SUBMITS,
        "attempts_made": len(session.attempts_log), "success": success, "codegen_model": model,
        "data_resource": data_resource, "attempts_log": session.attempts_log,
        "agent_tool_calls": session.tool_calls, "agent_trace": session.trace, "agent_final_message": final_message,
        "final_output": session.best_success["output"] if success else None,
        "plot_path": session.best_success.get("plot_path") if success else None,
        "final_error": None if success else (session.last_final_error or error or "geen enkele eindrun ingediend"),
        "generated_at": datetime.now().isoformat(), "duration_seconds": duration,
        "reproducibility": _reproducibility(model, (session.best_success or {}).get("pip_freeze")),
    }
    print(f"[agent] klaar: succes={success}, {session.tool_calls} tool-aanroepen, {session.submits} indiening(en), {duration}s")
    return report
