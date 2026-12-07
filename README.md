# Who Gets to Win? Competition in Formula 1, 2000–2025

Niteesh Kumar and Sowmya Dadheech  
DATA 512, A7 Final Project Report  
Updated December 7, 2026

## Scientific abstract

We analyze 10,550 driver results from 503 Grands Prix during 2000–2025 to examine how wins and podiums were shared and how starting position relates to podium outcomes. Team win concentration was highest in 2023 and lowest in 2024 in the full-calendar study. Two teams won in 2023 but six reached the podium. An exploratory multilevel logistic model accounting for circuit, driver, team-season, and season differences estimated a latest-period conditional odds ratio of 39.7 for starts 1–3 versus 7–10, with an approximate variational-Bayes 95% credible interval of 19.6–80.4. Separately, a neural network with two hidden layers had worse 2022–2025 test log loss than regularized logistic regression, 0.289 versus 0.253. We recommend presenting team dominance alongside podium breadth and starting-grid context. These observational results do not establish regulation effects, driver talent, or audience enjoyment.

## Start here

- [`F1_Final_Report.ipynb`](F1_Final_Report.ipynb): complete written report, **all cleaning and analysis code**, executed outputs, graphics, and the original A4/A5 text in Appendix A.
- [`F1_Final_Report.pdf`](F1_Final_Report.pdf): static copy of the executed notebook, including code, outputs, references, and appendices.
- [`requirements.txt`](requirements.txt): tested direct dependencies for Python 3.12.
- [`data/manifest.json`](data/manifest.json): request URLs, retrieval times, response kinds, API totals, and SHA-256 checksums.
- [`data/raw/`](data/raw/): full cached Jolpica snapshot, including calendar and paginated results for all 26 seasons. A sample is unnecessary because the full input is small.
- [`data/processed/results.csv`](data/processed/results.csv): flattened table, without birth dates or nationalities.
- [`outputs/`](outputs/): numerical results, checks, exclusions, prediction records, settings, and optional serialized models.
- [`figures/`](figures/): every analysis graphic as PNG and PDF. Figures are also embedded in the notebook.
- [`download_data.py`](download_data.py): optional data-acquisition script. It performs no hidden cleaning or analysis.
- [`scripts/export_report.py`](scripts/export_report.py): reproducible PDF exporter for the executed notebook.
- [`presentation/`](presentation/): the final eight-slide A6 presentation, with a PDF copy. The report contains the fuller methods and limitations.

There are no helper analysis notebooks. All analysis steps are inline in the main notebook, separated by explanatory Markdown cells.

## Research questions and model purposes

1. How did driver and constructor win/podium concentration vary across seasons?
2. How did podium rates by starting-grid group vary across periods, including comparisons using a common mix of circuits?
3. Does the starting-grid association remain in a model including driver, team-season, and season differences?
4. Does a small deep neural network improve later-season probability estimates over a regularized logistic baseline?

The first two questions follow A5. The multilevel and predictive extensions were added after exploratory analysis and are explicitly labeled exploratory. The models answer different questions:

- **Observed rates:** what happened among the actual eligible starters.
- **Circuit-standardized GLM:** a model-based comparison using the same circuit weights across periods.
- **Multilevel logit:** conditional associations with partially pooled driver/team-season/season intercepts. Odds ratios are not probability ratios or causal effects.
- **Prediction benchmark:** model comparison on a retrospective chronological holdout. Its logistic baseline differs from the explanatory GLM.

## Reproduce the report

Use Python 3.12. From the repository root:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter nbconvert --to notebook --execute --inplace F1_Final_Report.ipynb
python scripts/export_report.py
```

On Windows, activate with `.venv\Scripts\activate`. Alternatively open the notebook in Jupyter, select the installed environment, and choose **Restart Kernel and Run All**. The notebook must run from the repository root so it can find `data/raw/`.

The cached snapshot makes network access unnecessary during analysis. Installing packages or refreshing inputs requires network access. The notebook writes derived files under `data/processed/`, `outputs/`, and `figures/`; it does not modify raw inputs. Runtime depends on the machine. Random seeds and the exact dependency versions are recorded. Small numerical differences can occur across BLAS libraries or hardware, especially in the approximate Bayesian fit.

### Temporal prediction split

- Initial fitting: 2000–2019, 7,882 starts.
- Validation: 2020–2021, 762 starts.
- Final refit: 2000–2021, 8,644 starts.
- Test: 2022–2025, 1,813 starts from 92 races.

Both predictive models receive grid position, season, circuit, driver ID, and constructor ID. Preprocessing fits only on the relevant fitting period. The neural architecture has 32 and 16 ReLU hidden units and a sigmoid output. Validation selects four epochs; logistic validation selects C=0.1 from 0.1, 1, and 10. Seed 512 is the primary neural run. Seeds 1024/2048 are sensitivity checks and are not selected by test performance. Test outcomes do not enter fitting or tuning. These seasons appeared in earlier descriptive work, so this is a retrospective evaluation rather than a preregistered prospective experiment.

## Input definitions and exclusions

The source unit is one driver classification per Grand Prix, keyed by `(season, round, driver)`. `position` is the provider's published finishing position; `grid` is its recorded starting-grid value; `status` is its classification status. `constructor` and `circuit` retain source IDs. `race_id` combines season and round. `podium` is 1 for positions 1–3 and 0 otherwise.

RQ1 uses all 10,550 published records. Grid analyses use 10,457 positive-grid starters and exclude 38 documented non-starters and 55 zero-grid starters. Retired starters remain non-podium outcomes. Zero-grid records appear separately in the sensitivity table rather than receiving an invented ordinal starting position. The common-circuit models use 7,579 starts from 364 races at 17 circuit IDs. The prediction benchmark uses all eligible positive-grid starts, so its population differs from that explanatory subset.

The processed table omits personal fields not needed for this study. Full raw payloads retain the provider's public metadata for auditability.

## Outputs and interpretation

- `validation.csv`: per-season coverage, source totals, and unique-record checks.
- `excluded_grid_records.csv` and `zero_grid_sensitivity.csv`: exclusions and separate zero-grid outcomes.
- `season_metrics.csv`: HHI, normalized HHI, top share, successful-competitor counts, and effective competitor counts.
- `calendar_sensitivity.csv`: means and 5th–95th percentile ranges over 500 equal-race samples. These are sensitivity ranges, not confidence intervals.
- `grid_rates.csv` and `common_circuit_rates.csv`: observed numerators, denominators, and podium rates.
- `adjusted_rates.csv` and `period_contrasts.csv`: circuit-standardized logistic estimates and exploratory race-clustered intervals.
- `link_sensitivity.csv`: probit-versus-logistic link check on the same circuit sample.
- `hierarchical_contrasts.csv`, `hierarchical_model.txt`, and `hierarchical_diagnostics.json`: approximate Bayesian conditional odds ratios and fit diagnostics. Mean-field inference can understate uncertainty.
- `neural_training_history.csv` and `logistic_tuning.csv`: validation-only model selection.
- `prediction_metrics.csv`, `heldout_predictions.csv`, `prediction_paired_bootstrap.csv`, and `prediction_calibration_bins.csv`: test metrics and audit records. The paired bootstrap resamples whole test races 2,000 times.
- `neural_seed_sensitivity.csv` and `prediction_settings.json`: fixed primary seed, additional seeds, and temporal design.
- `predictive_logistic.joblib` and `predictive_neural.joblib`: optional trained models with preprocessing. Only load serialized files you trust; rerunning the notebook regenerates them.
- `environment.json`: direct package versions.

## Verification

All 17 code cells ran successfully from an extraction of the submission ZIP. All 18 numerical CSV outputs matched the original run byte-for-byte in the tested environment. Raw snapshot checksums also matched. See [`outputs/reproduction_check.json`](outputs/reproduction_check.json). This verifies computation from the packaged inputs, not the external accuracy of the provider or every hardware/software environment.

## Data source, documentation, and license

Data provider: **Jolpica F1**, <https://api.jolpi.ca/ergast/f1/>. This is the same source used in A4/A5. The snapshot was retrieved December 2, 2026; exact timestamps and request URLs are in the manifest. We flatten JSON, derive variables, document exclusions, and aggregate results. Attribution and changes also appear in [`LICENSE_DATA.txt`](LICENSE_DATA.txt).

- [Provider repository](https://github.com/jolpica/jolpica-f1)
- [API documentation](https://github.com/jolpica/jolpica-f1/tree/main/docs)
- [Race results documentation](https://github.com/jolpica/jolpica-f1/blob/main/docs/endpoints/results.md)
- [Calendar documentation](https://github.com/jolpica/jolpica-f1/blob/main/docs/endpoints/races.md)
- [Rate limits](https://github.com/jolpica/jolpica-f1/blob/main/docs/rate_limits.md)
- [Terms of Use](https://github.com/jolpica/jolpica-f1/blob/main/TERMS.md)
- [CC BY-NC-SA 4.0 license deed](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- [CC BY-NC-SA 4.0 legal text](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en)

Jolpica data and adapted datasets are distributed under CC BY-NC-SA 4.0. Attribute the provider, use noncommercially, identify modifications, and preserve share-alike obligations. This data license statement does not grant a separate software license to all repository code.

### Optional data refresh

Preserve the existing snapshot before refreshing. Move `data/raw/` and `data/manifest.json` aside, then run:

```sh
python download_data.py
```

A refreshed provider snapshot may change results. Rerun every notebook cell and regenerate the PDF to keep the artifacts consistent. The existing cache is sufficient for exact reproduction of the supplied snapshot.

## Human-centered scope and limitations

The intended use is a more precise sports-media account of competition. Reader comprehension and engagement have not been measured. Public sporting records do not establish fairness, individual talent, demographic representation, or who can access the sport. Models describe associations and probability performance under specific assumptions. The source is community-maintained; circuit layouts, weather, reliability, and strategy are not fully represented. Do not use the results as a causal evaluation of regulation changes or as a ranking of personal merit.

The notebook discusses all limitations, records changes from A5, and retains the original planning documents.

## Related work and implementation references

- Mastromarco and Runkel (2009), [Rule changes and competitive balance in Formula One motor racing](https://doi.org/10.1080/00036840701349182).
- van Kesteren and Bergkamp (2023), [Bayesian analysis of Formula One race results](https://doi.org/10.1515/jqas-2022-0021).
- Paullada et al. (2021), [Data and its (dis)contents](https://doi.org/10.1016/j.patter.2021.100336).
- [statsmodels Bayesian binomial mixed models](https://www.statsmodels.org/stable/generated/statsmodels.genmod.bayes_mixed_glm.BinomialBayesMixedGLM.html).
- [scikit-learn MLPClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.neural_network.MLPClassifier.html), [LogisticRegression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html), and [log loss](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.log_loss.html).

## A7 submission

Submit the complete ZIP, or the repository link if the course staff have access. A private repository requires access for the course usernames `sayamindu`, `neangab`, and `vishnupriyanr`. This README does not imply those invitations have been sent.
