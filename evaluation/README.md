# Evaluatie

Eén submap per evaluatie-onderdeel. Het evaluatieplan ([`docs/evaluation_plan.md`](../docs/evaluation_plan.md), 28 okt 2026)
heeft vijf kernevaluaties, elk met een vooraf vastgelegde drempel, op acht evaluatieonderwerpen uit acht CS-gebieden
(`pipeline_metrics/topics.py`, `EVALUATION_TOPICS`); E1, E3 en E5 hebben geen API-kost.

| Map | Evaluatie | Drempel | Status |
|---|---|---|---|
| [`grounding_audit/`](grounding_audit) | **E1** -- zijn getallen en citaties herleidbaar? | ≥ 95% onderscheidende resultaatgetallen herleidbaar; 0 niet-bestaande referenties; ≥ 85% gelabelde claims ondersteund | Gebouwd (28 okt) |
| [`baseline_comparison/`](baseline_comparison) | **E2** -- pipeline vs. losse prompts | beter dan beide baselines op elke E1-metriek | B1 bestaat; B2 + E1 op baselines nog te bouwen |
| [`gate_agreement/`](gate_agreement) | **E3** -- is de kwaliteitspoort het eens met een mens? | kappa ≥ 0.6; 0 ernstige fouten aanvaard; ≤ 1 kleine | Gebouwd (28 okt) |
| `../tests/fault_injection/` | **E4** -- vangen de controles geplante fouten? | 100% deterministisch, ≥ 80% LLM-gebaseerd | Nog te bouwen |
| [`pipeline_metrics/`](pipeline_metrics) | **E5** -- voltooiing, kost en tijd | ≥ 7/8 compleet; mediaan ≤ €10 en ≤ 12 u per run | Bijgewerkt (28 okt) |
| [`model_comparison/`](model_comparison) | Modelkeuze-verantwoording (22 sep) | -- | Afgerond |

`run_data.py` leest een runverslag in (thesis, experimenten, uitvoerrondes) en wordt door alle evaluaties
gedeeld. Offline tests: `python tests/test_evaluation.py`.

## Draaien

```bash
# E1 (per run; --thesis voor een andere thesisversie, --offline = referenties enkel uit de cache)
python evaluation/grounding_audit/audit_thesis.py --run outputs/runs/<run>.json
python evaluation/grounding_audit/audit_thesis.py --score-claims evaluation/grounding_audit/output/<..._claims.csv>

# E3 (over alle runs; daarna labels.csv invullen, pas dan scoren)
python evaluation/gate_agreement/make_sheets.py --since 2026-10-01 --label eval
python evaluation/gate_agreement/score_agreement.py evaluation/gate_agreement/output/eval

# E5 (enkel de evaluatieruns: vanaf de dag van architecture-v1, enkel de acht evaluatieonderwerpen uit topics.EVALUATION_TOPICS)
python evaluation/pipeline_metrics/evaluate_pipeline_runs.py --since 2026-11-01 --evaluation-topics
```

## Kansniveau bij het herleiden van getallen (E1)

De output van één experiment bevat al snel meer dan 10.000 getallen (per run, per epoch). Een getal met twee
of drie beduidende cijfers (0.42, 57.3) komt daar bijna altijd toevallig in voor: gemeten op de run van 26
oktober ~99% voor 0.xx en ~70% voor 0.xxx. Een gewoon "% herleidbaar" zegt dan niets. De audit schat daarom per
getal het kansniveau (willekeurige getallen met hetzelfde formaat) en past de drempel enkel toe op
**onderscheidende** getallen (kansniveau ≤ 20%). Positieve controle (28 okt): van bewust verzonnen
onderscheidende getallen in een resultatenhoofdstuk bleef 14,5% "herleidbaar", van de echte 100%.

Dit geldt ook voor de nummercontrole in de schrijfstap (`thesis_writing/fact_sheet.py`, `NumberIndex`): een
verzonnen getal met weinig decimalen valt daar door de mazen. Relevant voor E4 en de discussie.

Elke submap schrijft naar een eigen `output/`-map met tijdgestempelde resultaatbestanden; niets wordt overschreven.
