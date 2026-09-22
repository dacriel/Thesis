# Evaluatie

Eén submap per evaluatie-onderdeel (zie de student se "Evaluation Ideas"-lijst, A t/m G).

| Map | Onderdeel | Status |
|---|---|---|
| [`model_comparison/`](model_comparison) | Modelkeuze-verantwoording: DeepSeek/Kimi/gpt-4o-mini vs. GPT-4o-baseline, per pipeline-stap | Afgerond (22 sep) |
| [`pipeline_metrics/`](pipeline_metrics) | Puntje A -- kwantitatieve pipeline-metrieken: succesratio, zelfcorrectie-efficiëntie, tijd/kost per stage, over een gevarieerde steekproef van CS-subvelden | In opbouw |

Elke submap heeft zijn eigen code (herbruikt, waar mogelijk, de ECHTE productiefuncties i.p.v. losse testkopieën) en een `output/`-map met de gegenereerde, tijdgestempelde resultaatbestanden (JSON + waar relevant Markdown/HTML). Niets in `output/` wordt overschreven -- elke run krijgt een nieuwe timestamp, zodat niets verloren gaat.
