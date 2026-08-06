# Thesis — Geautomatiseerde literatuurstudie-pipeline

Deze pipeline zoekt papers op arXiv, vat ze samen met GPT-4o (met een ingebouwde
hallucinatiecheck), en schrijft er een samenhangend literatuurstudie-hoofdstuk over —
opgedeeld in meerdere subonderwerpen.

## Mappenstructuur

```
Thesis/
├── pipeline/                  scripts — draai ze vanuit de Thesis-rootmap
│   ├── literature_study.py    kernmodule: arXiv-zoeken, PDF ophalen, samenvatten,
│   │                          hallucinatiecheck (ook los draaibaar voor één smal
│   │                          onderwerp, zie onderaan)
│   ├── literature_chapter.py  hulpmodule: helperfuncties (referenties, paper-
│   │                          blokken opmaken, hoofdstuk opslaan) hergebruikt door
│   │                          generate_chapter.py
│   ├── generate_outline.py    STAP 1: breed onderwerp -> 4-6 subonderwerpen
│   ├── run_chapter_pipeline.py STAP 2: outline -> per subonderwerp papers zoeken,
│   │                          samenvatten en controleren (met gedeelde cache over
│   │                          subonderwerpen heen)
│   └── generate_chapter.py    STAP 3: per-subsectie data -> één samenhangend
│                              hoofdstuk (eerst elke subsectie apart schrijven,
│                              dan titel/inleiding/synthese toevoegen)
│
├── data/
│   ├── outlines/               gegenereerde outlines (JSON)
│   ├── papers/                 per hoofdonderwerp: per-subsectie paper-extracties
│   │                            (JSON) + een paper_index.json (welk paper in welke
│   │                            subsectie gebruikt is)
│   ├── pdfs/                   gedownloade PDF's van arXiv
│   └── chapters/                de uiteindelijke literatuurstudie-hoofdstukken (.md)
│
├── archive/                    oude/niet meer gebruikte scripts (bv. een vroege,
│                                voorloper-versie van literature_study.py)
│
├── .env                        bevat OPENAI_API_KEY
└── venv/                       Python virtual environment
```

## De volledige pipeline draaien

Draai deze commando's vanuit de **Thesis-rootmap** (niet vanuit `pipeline/`), zodat
alles in `data/` terechtkomt:

```bash
python pipeline/generate_outline.py
python pipeline/run_chapter_pipeline.py
python pipeline/generate_chapter.py
```

- `generate_outline.py`: hoofdonderwerp staat hardcoded in `if __name__ == "__main__":`
  onderaan het bestand — pas dat aan voor een nieuw onderwerp.
- `run_chapter_pipeline.py`: `max_results` in hetzelfde blok bepaalt hoeveel papers
  er maximaal per subsectie gezocht worden (kostenafweging).
- `generate_chapter.py`: leest automatisch de meest recente outline + bijhorende
  paper-data in en schrijft het hoofdstuk naar `data/chapters/`.

## Eén smal onderwerp (zonder outline/subsecties)

Voor een snelle test op één enkel, smal onderwerp (geen opdeling in subsecties) kan
je ook rechtstreeks draaien:

```bash
python pipeline/literature_study.py
python pipeline/literature_chapter.py
```

(ook hier: onderwerp staat hardcoded onderaan `literature_study.py`)

## Kostenbewust testen

Elke stap leest de output van de vorige stap gewoon van schijf. Wil je bv. enkel de
manier van hoofdstuk-schrijven bijstellen, dan volstaat het om enkel
`generate_chapter.py` opnieuw te draaien op reeds bestaande data in `data/papers/` —
dat kost maar een fractie van een volledige pipeline-run.
