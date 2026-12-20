# Grounding audit — naive_codex_Coverage_guided_versus_random_input_generation_for_20261209_184123

Gegenereerd: 2026-12-09T18:44:19.940303

## Drempels

| Controle | Waarde | Drempel | Gehaald |
| --- | --- | --- | --- |
| discriminative_result_numbers_traceable | 0.0 | >= 0.95 (n=40) | False |
| nonexistent_references | 7 | == 0 | False |
| claims | zie --score-claims na het labelen |  | None |

## Getallen

Resultaatgetallen in de resultaathoofdstukken: 40, herleidbaar 0.0 (bij toeval verwacht: 0.0). Onderscheidend (kansniveau <= 0.2): 40, herleidbaar 0.0.

| Hoofdstuk | Getallen | Herleidbaar | Resultaatgetallen | Herleidbaar | output | code | design | environment | literature |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| results | 89 | 0 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |

Niet herleidbaar (89):

- [results] **60**: The study design compares two generators—(1) uniform random generation and (2) greybox coverage-guided generation—across 60 Python functions and 1,800 first-order mutants.
- [results] **1,800**: The study design compares two generators—(1) uniform random generation and (2) greybox coverage-guided generation—across 60 Python functions and 1,800 first-order mutants.
- [results] **72.9** (resultaat): In an illustrative analysis dataset (to demonstrate reporting style), coverage-guided generation achieves a higher mean mutation score (72.9%) than random generation (54.2%), faster median time-to-fir
- [results] **54.2** (resultaat): In an illustrative analysis dataset (to demonstrate reporting style), coverage-guided generation achieves a higher mean mutation score (72.9%) than random generation (54.2%), faster median time-to-fir
- [results] **3.1** (resultaat): In an illustrative analysis dataset (to demonstrate reporting style), coverage-guided generation achieves a higher mean mutation score (72.9%) than random generation (54.2%), faster median time-to-fir
- [results] **0.001** (resultaat): Non-parametric tests show statistically significant differences (Mann–Whitney U, p < 0.001; Cliff’s δ = 0.61).
- [results] **0.61** (resultaat): Non-parametric tests show statistically significant differences (Mann–Whitney U, p < 0.001; Cliff’s δ = 0.61).
- [results] **60**: - Subjects: 60 Python functions (pure functions, deterministic, no I/O).
- [results] **1,800**: - Mutants: 1,800 first-order mutants (30/function average), generated with standard operator replacement, relational negation, constant perturbation, and statement deletion.
- [results] **30**: - Mutants: 1,800 first-order mutants (30/function average), generated with standard operator replacement, relational negation, constant perturbation, and statement deletion.
- [results] **30**: - Trials: 30 independent runs per function per strategy.
- [results] **10,000**: - Budget per run: 10,000 generated inputs or 60 seconds, whichever comes first.
- [results] **60**: - Budget per run: 10,000 generated inputs or 60 seconds, whichever comes first.
- [results] **1,000**: - **Kills per 1,000 inputs**.
- [results] **95** (resultaat): - 95% bootstrap confidence intervals for mean differences.
- [results] **60**: Across 60 functions:
- [results] **54.2** (resultaat): - **Random:** mean MS = **54.2%** (SD 8.1), median 53.7%.
- [results] **8.1** (resultaat): - **Random:** mean MS = **54.2%** (SD 8.1), median 53.7%.
- [results] **53.7** (resultaat): - **Random:** mean MS = **54.2%** (SD 8.1), median 53.7%.
- [results] **72.9** (resultaat): - **Coverage-guided:** mean MS = **72.9%** (SD 7.4), median 73.5%.
- [results] **7.4** (resultaat): - **Coverage-guided:** mean MS = **72.9%** (SD 7.4), median 73.5%.
- [results] **73.5** (resultaat): - **Coverage-guided:** mean MS = **72.9%** (SD 7.4), median 73.5%.
- [results] **18.7** (resultaat): - Mean absolute improvement: **+18.7 percentage points**.
- [results] **34.5** (resultaat): - Relative improvement: **+34.5%** over random baseline.
- [results] **594**: - Mann–Whitney U = 594, **p < 0.001**
- [results] **0.001** (resultaat): - Mann–Whitney U = 594, **p < 0.001**
- [results] **0.61** (resultaat): - Cliff’s δ = **0.61** (large effect)
- [results] **95** (resultaat): - 95% CI for mean difference: **[15.9, 21.2] pp**
- [results] **15.9** (resultaat): - 95% CI for mean difference: **[15.9, 21.2] pp**
- [results] **21.2** (resultaat): - 95% CI for mean difference: **[15.9, 21.2] pp**
- [results] **1.87** (resultaat): | Median TTFK (s) | 1.87 | 0.63 | -1.24 s |
- [results] **0.63** (resultaat): | Median TTFK (s) | 1.87 | 0.63 | -1.24 s |
- [results] **1.24** (resultaat): | Median TTFK (s) | 1.87 | 0.63 | -1.24 s |
- [results] **1,000**: | Kills / 1,000 inputs | 7.9 | 12.8 | +4.9 |
- [results] **7.9** (resultaat): | Kills / 1,000 inputs | 7.9 | 12.8 | +4.9 |
- [results] **12.8** (resultaat): | Kills / 1,000 inputs | 7.9 | 12.8 | +4.9 |
- [results] **4.9** (resultaat): | Kills / 1,000 inputs | 7.9 | 12.8 | +4.9 |
- [results] **41**: | Unique branch edges (median) | 41 | 127 | 3.10× |
- [results] **127**: | Unique branch edges (median) | 41 | 127 | 3.10× |
- [results] **3.10** (resultaat): | Unique branch edges (median) | 41 | 127 | 3.10× |
- [results] **0.46** (resultaat): | AUKC (normalized 0–1) | 0.46 | 0.71 | +0.25 |
- [results] **0.71** (resultaat): | AUKC (normalized 0–1) | 0.46 | 0.71 | +0.25 |
- [results] **0.25** (resultaat): | AUKC (normalized 0–1) | 0.46 | 0.71 | +0.25 |
- [results] **0.001** (resultaat): Significance for TTFK and edge discovery: **p < 0.001** each (Mann–Whitney).
- [results] **8**: Functions grouped by control-flow complexity (cyclomatic complexity threshold = 8):
- [results] **28**: - **Low complexity (n=28):**
- [results] **60.4** (resultaat): - Random MS: 60.4%
- [results] **71.2** (resultaat): - Coverage-guided MS: 71.2%
- [results] **10.8** (resultaat): - Gain: +10.8 pp
- [results] **32**: - **High complexity (n=32):**
- [results] **48.6** (resultaat): - Random MS: 48.6%
- [results] **74.5** (resultaat): - Coverage-guided MS: 74.5%
- [results] **25.9** (resultaat): - Gain: +25.9 pp
- [results] **23.1** (resultaat): - Relational operator mutants: +23.1 pp
- [results] **26.4** (resultaat): - Conditional boundary mutants: +26.4 pp
- [results] **11.2** (resultaat): - Arithmetic replacement mutants: +11.2 pp
- [results] **14.8** (resultaat): - Constant perturbation mutants: +14.8 pp
- [results] **1,800**: Out of 1,800 mutants:
- [results] **94**: - 94 flagged as stillborn (compile/import failure): removed.
- [results] **163**: - 163 suspected equivalent after manual triage and timeout-based screening.

## Referenties

11 referenties: {'not_found': 7, 'metadata_mismatch': 4}.
Niet-papers (figuur, dataset, ...): 2.
Citaten in de tekst: 0, zonder referentie: 0.

- not_found: Andrews (2005) Proceedings of ICSE 2005
- not_found: Böhme (2016) Proceedings of CCS 2016
- not_found: Claessen (2000) ICFP 2000
- not_found: DeMillo (1978) Computer
- not_found: Fraser (2011) Proceedings of FSE 2011
- metadata_mismatch: Godefroid (2012) Communications of the ACM
- metadata_mismatch: Jia (2011) IEEE Transactions on Software Engineering
- not_found: Klees (2018) Proceedings of CCS 2018
- metadata_mismatch: Manes (2019) IEEE Transactions on Software Engineering
- metadata_mismatch: Miller (1990) Communications of the ACM
- not_found: Papadakis (2019) Advances in Computers
