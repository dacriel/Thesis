"""Centrale plaats van alle uitvoermappen (28 okt 2026).

Alle gegenereerde bestanden staan onder outputs/, de codemappen bevatten enkel code. De paden zijn
bewust RELATIEF t.o.v. de huidige werkmap (= de repo-root bij een gewone run): de dry run en de
testbank doen een os.chdir naar een eigen werkmap, zodat hun nep-output daar belandt en niet tussen
de echte resultaten. Verplaats je ooit een map, dan is dit het enige bestand dat moet veranderen."""
import os

OUTPUTS = "outputs"

# Literatuurstudie
LITERATURE = os.path.join(OUTPUTS, "literature")
OUTLINES = os.path.join(LITERATURE, "outlines")
PAPERS = os.path.join(LITERATURE, "papers")
PDFS = os.path.join(LITERATURE, "pdfs")                       # niet in git (groot, herdownloadbaar)
CHAPTERS = os.path.join(LITERATURE, "chapters")               # hoofdstuk (.md) + bewijstabel (_evidence.json)
SELECTION_PREVIEWS = os.path.join(LITERATURE, "selection_previews")

# Experimenten
RESEARCH_DESIGN = os.path.join(OUTPUTS, "research_design")    # programma, hypotheses, ontwerpen, validatie
EXECUTION = os.path.join(OUTPUTS, "execution")
INTERPRETATION = os.path.join(OUTPUTS, "interpretation")

# Thesis
THESIS = os.path.join(OUTPUTS, "thesis")
WRITING_BENCH = os.path.join(OUTPUTS, "writing_bench")
GRADING = os.path.join(OUTPUTS, "grading")
FINAL = os.path.join(OUTPUTS, "final")                        # eindpakket per run


def topic_folder(base: str, topic: str) -> str:
    """Map per onderwerp (bv. de papers van de literatuurstudie). Ingekort tot 60 tekens: Windows staat
    standaard geen paden > 260 tekens toe, en een lang onderwerp + lange subonderwerptitel kwam daar
    met de extra mapdiepte van outputs/literature/ over."""
    return os.path.join(base, topic.replace(" ", "_").replace("/", "_")[:60])


# Runverslagen
RUNS = os.path.join(OUTPUTS, "runs")
CHECKPOINTS = os.path.join(RUNS, "checkpoints")               # niet in git
CONSOLE_LOGS = os.path.join(RUNS, "console_logs")             # niet in git
