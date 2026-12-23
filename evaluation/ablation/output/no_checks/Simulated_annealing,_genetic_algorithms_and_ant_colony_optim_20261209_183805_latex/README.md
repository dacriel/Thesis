# LaTeX-project voor: Simulated annealing, genetic algorithms and ant colony optimisation for the travelling salesman problem under equal compute budgets

Gegenereerd op 09 December 2026 door `thesis_writing/write_latex_project.py`,
op basis van het officiële UGent FEA-sjabloon (zie `ATTRIBUTION` verderop).

## Importeren

**Overleaf**: maak een nieuw project aan via "Upload Project" en upload deze hele
map als .zip. Stel `main.tex` in als hoofdocument (staat standaard al goed).

**Lokaal (TeX Live + VS Code + LaTeX Workshop)**: open deze map, `main.tex` is
het hoofdocument. Zie ook de uitgebreide uitleg in de originele sjabloon-
`README.md` op https://github.ugent.be/aavdiere/ugent-thesis-latex-template.

## Extended Abstract

`extended-abstract/main.tex` is een APART, zelfstandig compileerbaar document
(zoals het officiële sjabloon dat ook verwacht -- `\extendedabstract{}` in
`header.tex` verwijst naar een AL GECOMPILEERDE PDF). Compileer dit apart en
plaats de resulterende `extended-abstract.pdf` in de hoofdmap van dit project
om hem in de hoofdthesis te laten meecompileren; ontbreekt dat bestand, dan
slaat de hoofdthesis deze sectie gewoon over (`\IfFileExists`) i.p.v. te falen.

## Bekende beperking

Dit project is **niet lokaal gecompileerd/geverifieerd** -- er is in de
omgeving waarin dit gegenereerd werd geen LaTeX-toolchain beschikbaar
(geen pdflatex/latexmk). De structuur volgt zo nauwkeurig mogelijk de officiële
class-file, en tekst is met zorg voor LaTeX-speciale tekens (%, &, #, _, $, {, },
~, ^, \\) omgezet, maar compileerfouten kunnen niet met zekerheid uitgesloten
worden zonder een echte compilatie.

Referenties worden nog als doorlopende tekst geciteerd ("(Auteur, Jaar)"),
niet via `\cite{}` -- `references.bib` bevat wel alle bronnen (via
`\nocite{*}` verschijnen ze allemaal in de bibliografie).
