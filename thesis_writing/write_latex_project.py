import os
import re
import sys
import shutil
from datetime import datetime

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ---------------------------------------------------------
# LaTeX-project op basis van het officiële UGent FEA-sjabloon (nieuw, 9 september
# 2026, op studentenvraag: "ik wil de layout eens zien in latex vorm... zorg dat
# er een latex project wordt aangemaakt dat ik makkelijk kan importeren").
# ---------------------------------------------------------
# Bron van het sjabloon zelf (ugent-thesis.cls + logo's, letterlijk overgenomen,
# zie thesis_writing/latex_template/ATTRIBUTION.md): de student gaf de link
# https://github.ugent.be/aavdiere/ugent-thesis-latex-template -- ÉÉN keer
# opgehaald en lokaal in de repo gezet (thesis_writing/latex_template/), zodat
# elke pipeline-run GEEN herhaalde afhankelijkheid heeft van dat (interne,
# authenticatie-vereisende) UGent GitHub op het moment van draaien.
#
# BELANGRIJKE, EERLIJKE BEPERKING: er is in deze omgeving GEEN LaTeX-toolchain
# beschikbaar (geen pdflatex/latexmk) -- dit project is dus NIET lokaal
# gecompileerd/geverifieerd. De structuur volgt zo nauwkeurig mogelijk de
# officiële class-file (zie ugent-thesis.cls, \makefront) en is met zorg qua
# LaTeX-escaping opgebouwd, maar de student moet dit zelf compileren (Overleaf:
# de hele map als zip uploaden, of TeX Live lokaal) om compileerfouten met
# zekerheid uit te sluiten.
#
# GEEN Markdown->LaTeX-conversie via een LLM: de inhoud zelf is al gegrond en
# gevalideerd (zie write_thesis_chapters.py) -- een LLM-conversiestap zou enkel
# risico toevoegen (parafrasering, weggelaten nuances) zonder waarde. In plaats
# daarvan een MECHANISCHE, deterministische converter hieronder, die enkel de
# markdown-constructies afhandelt die de eigen schrijf-prompts ook effectief
# produceren (koppen, vet/cursief, links, codeblokken, lijsten, een enkele
# tabel, en de eigen Python-ingevoegde figuur-/referentieblokken).

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "latex_template")


# ---------------------------------------------------------
# LaTeX-escaping + inline Markdown -> LaTeX
# ---------------------------------------------------------

_LATEX_SPECIAL_CHARS = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}


def _escape_latex(text: str) -> str:
    """Escapet LaTeX-speciale tekens in PURE platte tekst (geen markdown-syntax
    meer aanwezig op dit punt -- zie _convert_inline(), dat dit pas AANROEPT
    op de tekststukken TUSSEN herkende markdown-constructies, nooit op de
    constructies zelf)."""
    return "".join(_LATEX_SPECIAL_CHARS.get(ch, ch) for ch in text)


def _convert_inline(text: str) -> str:
    """Zet inline Markdown (vet, cursief, inline-code, links) om naar LaTeX, en
    escapet al het overige als platte tekst. Verwerkingsvolgorde is belangrijk:
    eerst de constructies die zelf backslashes/accolades bevatten (links, inline-
    code) apart houden via placeholders, dan vet/cursief, dan pas de rest
    escapen -- zodat een escape nooit een net gegenereerd LaTeX-commando kapot
    maakt."""
    placeholders: list[str] = []

    def _stash(latex_snippet: str) -> str:
        placeholders.append(latex_snippet)
        return f"\x00{len(placeholders) - 1}\x00"

    # 1. Inline-code (`...`) -- letterlijk, geen verdere markdown-verwerking erin.
    def _code_sub(m: re.Match) -> str:
        return _stash(r"\texttt{" + _escape_latex(m.group(1)) + "}")
    text = re.sub(r"`([^`]+)`", _code_sub, text)

    # 2. Links [tekst](url) -- url wordt NIET ge-escaped als platte tekst (het is
    # een URL), enkel de zichtbare tekst.
    def _link_sub(m: re.Match) -> str:
        label, url = m.group(1), m.group(2)
        return _stash(r"\href{" + url.replace("#", r"\#").replace("%", r"\%") + "}{" + _escape_latex(label) + "}")
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link_sub, text)

    # 3. Vet (**...**) vóór cursief (*...*), anders herkent de cursief-regex de
    # buitenste sterretjes van een vet-stuk verkeerd.
    def _bold_sub(m: re.Match) -> str:
        return _stash(r"\textbf{" + _escape_latex(m.group(1)) + "}")
    text = re.sub(r"\*\*([^*]+)\*\*", _bold_sub, text)

    def _italic_sub(m: re.Match) -> str:
        return _stash(r"\textit{" + _escape_latex(m.group(1)) + "}")
    text = re.sub(r"\*([^*]+)\*", _italic_sub, text)

    # 4. Al het overige is platte tekst -- nu pas escapen.
    text = _escape_latex(text)

    # 5. Placeholders terugzetten (NA het escapen, anders worden de \x00-tekens
    # of de teruggezette LaTeX-code zelf per ongeluk ge-escaped).
    for i, snippet in enumerate(placeholders):
        text = text.replace(f"\x00{i}\x00", snippet)

    return text


# ---------------------------------------------------------
# Block-niveau Markdown -> LaTeX
# ---------------------------------------------------------

def _strip_leading_h1(markdown_text: str) -> str:
    """Verwijdert de allereerste '# Titel'-regel (die elders al als hoofdstuk-
    /sectietitel gebruikt wordt, bv. via \\chapter{...}) uit de body, zodat ze
    niet dubbel verschijnt."""
    lines = markdown_text.lstrip().split("\n")
    if lines and lines[0].startswith("# "):
        return "\n".join(lines[1:]).lstrip("\n")
    return markdown_text


def _convert_table(table_lines: list[str]) -> str:
    """Zet een eenvoudige Markdown-tabel (| a | b |) om naar een LaTeX
    tabular-omgeving. De tweede regel (|---|---|) wordt enkel gebruikt om het
    aantal kolommen te bepalen, niet inhoudelijk omgezet."""
    rows = [r.strip().strip("|").split("|") for r in table_lines if not re.match(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$", r)]
    if not rows:
        return ""
    num_cols = len(rows[0])
    col_spec = "l" * num_cols
    lines = [r"\begin{center}", r"\begin{tabular}{" + col_spec + "}", r"\hline"]
    for i, row in enumerate(rows):
        cells = [_convert_inline(c.strip()) for c in row[:num_cols]]
        while len(cells) < num_cols:
            cells.append("")
        lines.append(" & ".join(cells) + r" \\")
        if i == 0:
            lines.append(r"\hline")
    lines.append(r"\hline")
    lines.append(r"\end{tabular}")
    lines.append(r"\end{center}")
    return "\n".join(lines)


def _figure_block(image_line: str, caption_line: str | None, figures_dir_ref: str) -> str:
    """Zet een door onze eigen Python-code ingevoegd figuurblok
    ('![alt](bestand.png)' gevolgd door '*Figure N: ...*') om naar een LaTeX
    figure-omgeving. figures_dir_ref is het relatieve pad-voorvoegsel waaronder
    de afbeeldingen in het LaTeX-project staan (zie build_latex_project())."""
    m = re.match(r"!\[[^\]]*\]\(([^)]+)\)", image_line)
    filename = m.group(1) if m else image_line
    caption_text = "Autonomously generated visualization."
    if caption_line:
        cap_m = re.match(r"\*(.+)\*\s*$", caption_line.strip())
        if cap_m:
            caption_text = cap_m.group(1)
            caption_text = re.sub(r"^Figure\s+\d+:\s*", "", caption_text)
    return (
        r"\begin{figure}[h]" + "\n"
        r"\centering" + "\n"
        rf"\includegraphics[width=0.8\textwidth]{{{figures_dir_ref}{filename}}}" + "\n"
        rf"\caption{{{_convert_inline(caption_text)}}}" + "\n"
        r"\end{figure}"
    )


def markdown_body_to_latex(markdown_text: str, figures_dir_ref: str = "../../figures/") -> str:
    """
    Zet een volledig Markdown-hoofdstuk (ZONDER de leidende '# Titel'-regel, zie
    _strip_leading_h1()) om naar LaTeX-body-tekst, blok per blok:
    - '## ...' -> \\section{...}, '### ...' -> \\subsection{...}
    - ```lang ... ``` -> verbatim-omgeving (geen syntax-highlighting nodig --
      basis 'verbatim' is altijd beschikbaar, geen extra package-afhankelijkheid)
    - '- item' / '1. item' -> itemize/enumerate
    - '| a | b |'-tabellen -> tabular
    - '![...](...)' + volgende '*Figure N: ...*'-regel (eigen invoegsel, zie
      write_thesis_chapters.py) -> figure-omgeving
    - overige alinea's -> _convert_inline() (vet/cursief/links/escaping)
    """
    text = _strip_leading_h1(markdown_text)
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped.startswith("### "):
            heading = re.sub(r"^\d+\.\s*", "", stripped[4:])  # LaTeX nummert zelf
            out.append(r"\subsection{" + _convert_inline(heading) + "}")
            i += 1
        elif stripped.startswith("## "):
            heading = re.sub(r"^\d+\.\s*", "", stripped[3:])  # LaTeX nummert zelf
            out.append(r"\section{" + _convert_inline(heading) + "}")
            i += 1
        elif stripped.startswith("```"):
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # sluitende ```
            out.append(r"\begin{verbatim}" + "\n" + "\n".join(code_lines) + "\n" + r"\end{verbatim}")
        elif stripped.startswith("!["):
            caption_line = lines[i + 1].strip() if i + 1 < n and lines[i + 1].strip().startswith("*") else None
            out.append(_figure_block(stripped, caption_line, figures_dir_ref))
            i += 2 if caption_line else 1
        elif stripped.startswith("|"):
            table_lines = []
            while i < n and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            out.append(_convert_table(table_lines))
        elif re.match(r"^[-*]\s+", stripped):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip()))
                i += 1
            out.append(r"\begin{itemize}" + "\n"
                       + "\n".join(r"\item " + _convert_inline(item) for item in items)
                       + "\n" + r"\end{itemize}")
        elif re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            out.append(r"\begin{enumerate}" + "\n"
                       + "\n".join(r"\item " + _convert_inline(item) for item in items)
                       + "\n" + r"\end{enumerate}")
        else:
            para_lines = []
            while i < n and lines[i].strip() and not re.match(
                r"^(#{2,3}\s|```|!\[|\||[-*]\s|\d+\.\s)", lines[i].strip()
            ):
                para_lines.append(lines[i].strip())
                i += 1
            out.append(_convert_inline(" ".join(para_lines)))

    return "\n\n".join(out)


# ---------------------------------------------------------
# Referenties: de al opgemaakte Markdown-referentielijst terug-parsen naar
# gestructureerde velden (VEILIG, want het is ons EIGEN, deterministisch
# gegenereerde formaat -- zie literature/literature_chapter.py, format_references())
# ---------------------------------------------------------

_REFERENCE_LINE_RE = re.compile(
    r"^-\s+(?P<authors>.+?)\s+\((?P<year>[^)]*)\)\.\s+\*(?P<title>.+?)\*\.\s+"
    r"(?P<arxiv>\S+)\s+—\s+(?P<status>.+?)\.?\s*$"
)


def _parse_references(references_markdown: str | None) -> list[dict]:
    if not references_markdown:
        return []
    entries = []
    for line in references_markdown.split("\n"):
        m = _REFERENCE_LINE_RE.match(line.strip())
        if m:
            entries.append(m.groupdict())
    return entries


def _bibtex_key(entry: dict, index: int) -> str:
    first_author_last = entry["authors"].split(",")[0].split(" ")[-1] if entry["authors"] != "Unknown" else "unknown"
    slug = re.sub(r"[^A-Za-z0-9]", "", first_author_last).lower() or "ref"
    year = re.sub(r"[^0-9]", "", entry.get("year") or "") or "n.d."
    return f"{slug}{year}_{index}"


def _bibtex_authors(authors_str: str) -> str:
    # format_references() scheidt auteurs met ", " -- BibTeX verwacht " and ".
    if authors_str == "Unknown":
        return "Unknown"
    return " and ".join(a.strip() for a in authors_str.split(","))


def build_references_bib(references_markdown: str | None) -> str:
    """Bouwt een .bib-bestand uit de al gegenereerde referentielijst -- puur
    Python, GEEN LLM-stap, en GEEN nieuwe informatie t.o.v. wat er al stond."""
    entries = _parse_references(references_markdown)
    if not entries:
        return "% Geen referenties beschikbaar voor dit onderwerp.\n"

    blocks = []
    for i, entry in enumerate(entries, start=1):
        key = _bibtex_key(entry, i)
        url = entry["arxiv"]
        note = entry["status"]
        blocks.append(
            f"@misc{{{key},\n"
            f"  author = {{{_bibtex_authors(entry['authors'])}}},\n"
            f"  title = {{{{{entry['title']}}}}},\n"
            f"  year = {{{entry['year']}}},\n"
            f"  howpublished = {{{url}}},\n"
            f"  note = {{{note}}}\n"
            f"}}"
        )
    return "\n\n".join(blocks) + "\n"


# ---------------------------------------------------------
# Abstract: body + kernwoorden uit elkaar halen (het "**Keywords:** ..."-regel
# die ABSTRACT_SYSTEM_PROMPT in write_thesis_chapters.py voorschrijft)
# ---------------------------------------------------------

def _split_abstract(abstract_markdown: str) -> tuple[str, list[str]]:
    body_md = _strip_leading_h1(abstract_markdown)
    keywords: list[str] = []
    body_lines = []
    for line in body_md.split("\n"):
        m = re.match(r"\*\*Keywords:?\*\*\s*(.+)$", line.strip(), re.IGNORECASE)
        if m:
            keywords = [k.strip() for k in m.group(1).split(",") if k.strip()]
        else:
            body_lines.append(line)
    body_text = "\n".join(body_lines).strip()
    return _convert_inline(re.sub(r"\s+", " ", body_text)), keywords


# ---------------------------------------------------------
# Volledig LaTeX-project samenstellen
# ---------------------------------------------------------

CHAPTER_FOLDERS = [
    ("1_introduction", "Introduction", "introduction"),
    ("2_literature_review", "Literature Review", "literature_review"),
    ("3_method", "Method", "method"),
    ("4_results", "Results", "results"),
    ("5_discussion", "Discussion", "discussion"),
    ("6_conclusion", "Conclusion", "conclusion"),
    ("7_societal_reflection", "Societal Reflection", "reflection"),
]


def _write(path: str, content: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def build_latex_project(chapters: dict, output_dir: str,
                         copied_plot_dir: str | None = None, copied_plot_prefix: str | None = None) -> str:
    """
    Bouwt een volledig, direct te importeren LaTeX-project op basis van het
    officiële UGent FEA-sjabloon (thesis_writing/latex_template/) uit dezelfde
    'chapters'-dict die write_thesis_chapters() teruggeeft -- puur Python,
    GEEN LLM-stap: alle inhoud is al gegrond en gegenereerd, dit is enkel een
    ANDERE opmaak van diezelfde inhoud.

    copied_plot_dir/copied_plot_prefix: optioneel, de map + bestandsnaam-
    voorvoegsel waaronder save_thesis_chapters() de plots AL kopieerde (via
    _copy_plot_next_to_output(), zelfde naamgeving als "{prefix}_plot(_expN).png")
    -- als gegeven, wordt DAARUIT gekopieerd i.p.v. uit het originele, tijdelijke
    sandbox/runs/-pad in 'exp["plot_path"]' (dat na de run kan opgeruimd zijn).
    Zonder deze argumenten (bv. bij los gebruik van deze functie) wordt
    teruggevallen op het sandbox-pad zelf.

    Geeft het pad naar de projectmap terug (nog niet gezipt -- zie
    zip_latex_project()).
    """
    os.makedirs(output_dir, exist_ok=True)

    # 1. Statische sjabloonbestanden kopiëren (class-file + logo's + licentie).
    shutil.copyfile(os.path.join(TEMPLATE_DIR, "ugent-thesis.cls"),
                     os.path.join(output_dir, "ugent-thesis.cls"))
    shutil.copyfile(os.path.join(TEMPLATE_DIR, "LICENSE"),
                     os.path.join(output_dir, "LICENSE"))
    shutil.copytree(os.path.join(TEMPLATE_DIR, "logo", "english"),
                     os.path.join(output_dir, "logo", "english"), dirs_exist_ok=True)

    # 2. Abstract (body + kernwoorden apart, conform \\abstract{}/\\keywords{}).
    abstract_body, keywords = _split_abstract(chapters["abstract"])
    _write(os.path.join(output_dir, "abstract.tex"), abstract_body + "\n")

    # 3. Acknowledgements-slot hergebruikt voor de eerlijkheids-notitie (zie
    # write_thesis_chapters.py, _build_title_page(), zelfde grondprincipe: GEEN
    # verzonnen dankwoord voor een niet-bestaande menselijke auteur).
    acknowledgements_note = (
        "This document was generated entirely autonomously, end to end, by an AI "
        "research system -- including the literature review, the research "
        "programme and experiment design, the experiment execution and "
        "interpretation, and the writing of every chapter. No human intervened "
        "in its content during generation. This is a demonstration artifact "
        "produced by that autonomous system, developed as part of a student's "
        "own master's dissertation project about building such a system "
        "(Faculty of Engineering and Architecture, Ghent University). It is not "
        "an officially submitted UGent master's dissertation, so there are no "
        "personal acknowledgements to give."
    )
    _write(os.path.join(output_dir, "acknowledgements", "content.tex"), acknowledgements_note + "\n")

    # 4. Extended abstract: apart, zelfstandig compileerbaar mini-document (zie
    # ugent-thesis.cls, \\extendedabstract verwacht een REEDS GECOMPILEERDE PDF
    # -- \\makefront slaat deze sectie gewoon over als het bestand nog niet
    # bestaat, dus de hoofdthesis compileert ook zonder dat de student dit al
    # apart compileerde).
    ext_abstract_body = markdown_body_to_latex(chapters["extended_abstract"], figures_dir_ref="../figures/")
    ext_abstract_main = f"""\\documentclass{{article}}
\\usepackage[margin=2.5cm]{{geometry}}
\\usepackage{{hyperref}}
\\title{{{_convert_inline(chapters['topic'].capitalize())} --- Extended Abstract}}
\\author{{Autonomous AI Research System}}
\\date{{{datetime.now().strftime('%B %Y')}}}

\\begin{{document}}
\\maketitle

{ext_abstract_body}

\\end{{document}}
"""
    _write(os.path.join(output_dir, "extended-abstract", "main.tex"), ext_abstract_main)

    # 5. Figuren kopiëren (dezelfde bestanden als in het Markdown-document, zie
    # write_thesis_chapters.py, _build_appendices_and_figures()) + LaTeX
    # figure-omgevingen opbouwen om na Results in te voegen. BELANGRIJK: dit
    # gebeurt hier a.h.v. 'appendix_experiments' zelf (plot_path), NIET door
    # '![...]'-syntax te zoeken in chapters["results"] -- de rauwe 'chapters'-
    # dict die write_thesis_chapters() teruggeeft bevat de figuur-Markdown NIET
    # (die wordt pas in save_thesis_chapters() los toegevoegd aan de LOKALE
    # 'results_section'-variabele voor het .md-bestand, nooit teruggeschreven
    # naar 'chapters'). Zonder deze aparte opbouw zouden hier dus stilzwijgend
    # GEEN figuren in het LaTeX-document belanden.
    figures_dir = os.path.join(output_dir, "figures")
    os.makedirs(figures_dir, exist_ok=True)
    exps_for_figures = chapters.get("appendix_experiments") or []
    multi_figures = len(exps_for_figures) > 1
    figure_blocks_latex = []
    for exp in exps_for_figures:
        fname = f"plot{'_exp' + str(exp['index']) if multi_figures else ''}.png"
        source_path = None
        if copied_plot_dir and copied_plot_prefix:
            candidate = os.path.join(copied_plot_dir, f"{copied_plot_prefix}_{fname}")
            if os.path.isfile(candidate):
                source_path = candidate
        if source_path is None:
            plot_path = exp.get("plot_path")
            if plot_path and os.path.isfile(plot_path):
                source_path = plot_path
        if source_path is None:
            continue
        shutil.copyfile(source_path, os.path.join(figures_dir, fname))
        figure_number = exp['index'] if multi_figures else 1
        caption = "Visualization generated by the experiment code itself as part of its output."
        if multi_figures:
            caption = f"Experiment {exp['index']}: {caption}"
        figure_blocks_latex.append(
            r"\begin{figure}[h]" + "\n" + r"\centering" + "\n"
            + rf"\includegraphics[width=0.8\textwidth]{{figures/{fname}}}" + "\n"
            + rf"\caption{{{_convert_inline(caption)}}}" + "\n"
            + rf"\label{{fig:{figure_number}}}" + "\n"
            + r"\end{figure}"
        )

    # 6. Hoofdstukken (genummerd 1 t/m 7, zie CHAPTER_FOLDERS). De figuren
    # (hierboven opgebouwd) worden na de Results-tekst ingevoegd, zoals ook in
    # het Markdown-document (zie save_thesis_chapters()).
    for folder, title, key in CHAPTER_FOLDERS:
        content = chapters.get(key) or "*(No content was generated for this section.)*"
        body_latex = markdown_body_to_latex(content)
        if key == "results" and figure_blocks_latex:
            body_latex += "\n\n" + "\n\n".join(figure_blocks_latex)
        chapter_tex = f"\\chapter{{{_convert_inline(title)}}}\n\n{body_latex}\n"
        _write(os.path.join(output_dir, "chapters", folder, "content.tex"), chapter_tex)

    # 7. Appendices: code + ruwe data per experiment, als \\chapter per
    # experiment (zelfde inhoud als de Markdown-appendices, enkel andere opmaak).
    exps = chapters.get("appendix_experiments") or []
    multi = len(exps) > 1
    for exp in exps:
        label = f" {exp['index']}" if multi else ""
        parts = [f"\\chapter{{Experiment{label}: Code and Raw Results}}"]
        if exp.get("hypothesis"):
            parts.append(r"\section{Hypothesis}" + "\n" + _convert_inline(exp["hypothesis"]))
        if exp.get("code"):
            parts.append(
                r"\section{Experiment Code}" + "\n"
                "The following code was autonomously generated and executed (in an "
                "isolated sandbox) to run this experiment.\n\n"
                r"\begin{verbatim}" + "\n" + exp["code"] + "\n" + r"\end{verbatim}"
            )
        if exp.get("data") is not None:
            import json as _json
            parts.append(
                r"\section{Raw Results Data}" + "\n"
                "The raw contents of \\texttt{output.json} as written by the experiment code above.\n\n"
                r"\begin{verbatim}" + "\n"
                + _json.dumps(exp["data"], indent=2, ensure_ascii=False) + "\n" + r"\end{verbatim}"
            )
        folder = f"{exp['index']}_experiment" if multi else "experiment"
        _write(os.path.join(output_dir, "appendices", folder, "content.tex"), "\n\n".join(parts) + "\n")

    # 8. references.bib.
    _write(os.path.join(output_dir, "references.bib"), build_references_bib(chapters.get("references")))

    # 9. header.tex -- de variabelen die het sjabloon verwacht (zie
    # ugent-thesis.cls). Auteur/promotor/studentnummer worden bewust NIET
    # ingevuld met verzonnen namen (zie ook _build_title_page() in
    # write_thesis_chapters.py voor hetzelfde principe in de Markdown-versie).
    programme = chapters.get("programme")
    title = (programme or {}).get("overarching_question") or chapters["topic"].capitalize()
    keywords_tex = ",\n          ".join(keywords) if keywords else "autonomous research, " + chapters["topic"]
    header_tex = f"""% Automatisch gegenereerd door thesis_writing/write_latex_project.py -- niet
% handmatig bewerken als je de pipeline opnieuw laat draaien, wijzigingen gaan
% dan verloren. Kopieer dit bestand eerst als je manueel wil verderwerken.

\\title{{{_convert_inline(title)}}}
\\author{{Autonomous AI Research System}}

\\date{{{datetime.now().strftime('%B %Y')}}}
\\degree{{Master of Science}}
\\department{{Autonomous AI Research System (demonstration artifact)}}
\\faculty{{ea}}
\\academicyear{{{datetime.now().year - 1}-{datetime.now().year}}}

\\acknowledgements{{acknowledgements/content.tex}}
\\abstract{{abstract.tex}}
\\keywords{{{keywords_tex}}}
\\extendedabstract{{extended-abstract.pdf}}
\\bibliographyfile{{references}}
"""
    _write(os.path.join(output_dir, "header.tex"), header_tex)

    # 10. main.tex -- importeert elk hoofdstuk/appendix, \\nocite{*} zodat ALLE
    # referenties in de bibliografie verschijnen ook als een paper niet expliciet
    # met \\cite{} aangehaald werd in de lopende tekst (de hoofdstukken citeren
    # nog in doorlopende '(Auteur, Jaar)'-vorm, niet via \\cite{} -- zie de
    # toelichting bovenaan dit bestand).
    chapter_imports = "\n".join(f"    \\import{{chapters/{folder}/}}{{content.tex}}" for folder, _, _ in CHAPTER_FOLDERS)
    appendix_folders = (
        [f"{exp['index']}_experiment" for exp in exps] if multi
        else (["experiment"] if exps else [])
    )
    appendix_imports = "\n".join(f"    \\import{{appendices/{folder}/}}{{content.tex}}" for folder in appendix_folders)

    main_tex = f"""\\documentclass{{ugent-thesis}}

\\input{{header.tex}}

\\begin{{document}}
    \\makefront

    \\body
{chapter_imports}

    \\nocite{{*}}
    \\makebibliography

    \\appendix
{appendix_imports if appendix_imports else "    % Geen appendices beschikbaar."}

    \\makeback
\\end{{document}}
"""
    _write(os.path.join(output_dir, "main.tex"), main_tex)

    # 11. Uitleg voor de student -- zowel hoe te importeren als de eerlijke
    # beperking dat dit niet lokaal gecompileerd/geverifieerd werd.
    readme = f"""# LaTeX-project voor: {chapters['topic']}

Gegenereerd op {datetime.now().strftime('%d %B %Y')} door `thesis_writing/write_latex_project.py`,
op basis van het officiële UGent FEA-sjabloon (zie `ATTRIBUTION` verderop).

## Importeren

**Overleaf**: maak een nieuw project aan via "Upload Project" en upload deze hele
map als .zip. Stel `main.tex` in als hoofdocument (staat standaard al goed).

**Lokaal (TeX Live + VS Code + LaTeX Workshop)**: open deze map, `main.tex` is
het hoofdocument. Zie ook de uitgebreide uitleg in de originele sjabloon-
`README.md` op https://github.ugent.be/aavdiere/ugent-thesis-latex-template.

## Extended Abstract

`extended-abstract/main.tex` is een APART, zelfstandig compileerbaar document
(zoals het officiële sjabloon dat ook verwacht -- `\\extendedabstract{{}}` in
`header.tex` verwijst naar een AL GECOMPILEERDE PDF). Compileer dit apart en
plaats de resulterende `extended-abstract.pdf` in de hoofdmap van dit project
om hem in de hoofdthesis te laten meecompileren; ontbreekt dat bestand, dan
slaat de hoofdthesis deze sectie gewoon over (`\\IfFileExists`) i.p.v. te falen.

## Bekende beperking

Dit project is **niet lokaal gecompileerd/geverifieerd** -- er is in de
omgeving waarin dit gegenereerd werd geen LaTeX-toolchain beschikbaar
(geen pdflatex/latexmk). De structuur volgt zo nauwkeurig mogelijk de officiële
class-file, en tekst is met zorg voor LaTeX-speciale tekens (%, &, #, _, $, {{, }},
~, ^, \\\\) omgezet, maar compileerfouten kunnen niet met zekerheid uitgesloten
worden zonder een echte compilatie.

Referenties worden nog als doorlopende tekst geciteerd ("(Auteur, Jaar)"),
niet via `\\cite{{}}` -- `references.bib` bevat wel alle bronnen (via
`\\nocite{{*}}` verschijnen ze allemaal in de bibliografie).
"""
    _write(os.path.join(output_dir, "README.md"), readme)

    print(f"LaTeX-project samengesteld in: {output_dir}")
    return output_dir


def zip_latex_project(project_dir: str) -> str:
    """Zipt de projectmap zodat ze in één stap in Overleaf geïmporteerd kan
    worden ("Upload Project"). Geeft het pad naar het .zip-bestand terug."""
    archive_path = shutil.make_archive(project_dir, "zip", root_dir=project_dir)
    print(f"LaTeX-project gezipt naar: {archive_path}")
    return archive_path
