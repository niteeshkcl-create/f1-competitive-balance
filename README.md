# Who Gets to Win? Competition in Formula 1, 2000–2025
Niteesh Kumar and Sowmya Dadheech · DATA 512 · December 2, 2026

## Abstract
We analyzed 10,550 published Grand Prix results from 503 races during 2000–2025 to compare the distribution of wins and podiums and the association between starting grid position and podium finishes. Constructor win concentration was highest in 2023 (HHI 0.913) and lowest in 2024 (0.274). Six teams reached the podium in 2023 despite only two teams winning. A logistic model standardized over 17 recurring circuits estimated a 69.6% podium probability for top-three starts in 2022–2025, versus 3.5% for starts in positions 7–10. The results support reporting multiple aspects of competition in season reviews. Period comparisons remain observational and do not identify regulatory effects or audience engagement.

## Contents
- `F1_Final_Report.ipynb` contains the complete written study, all cleaning and analysis code, executed outputs and figures, and the historical A4/A5 planning text.
- `F1_Final_Report.pdf` is a complete static copy of the notebook, including code, outputs and appendices.
- `data/raw/` contains the full Jolpica input snapshot, paginated results and calendars for all 26 seasons.
- `data/manifest.json` records request URLs, retrieval times, kinds, API totals, and SHA-256 checksums.
- `data/processed/results.csv` is the flattened result table, with no birth dates or nationalities.
- `outputs/` holds validation checks, exclusions, descriptive and adjusted tables, the regression summary, environment versions, and the evidence summary.
- `figures/` holds PNG and PDF copies of every generated analysis chart.
- `download_data.py` is the optional acquisition script. It caches public API responses, respects retry headers, and writes the manifest. No analysis is hidden in that script.
- `requirements.txt` specifies the tested analysis and document-export versions.

## Reproduce the analysis
Use Python 3.12 or a compatible version supporting the listed packages. The tested Python version is recorded in the notebook. From the extracted project root:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m jupyter nbconvert --to notebook --execute --inplace F1_Final_Report.ipynb
```

On Windows, activate with `.venv\Scripts\activate`. Alternatively open the notebook in Jupyter and choose Restart Kernel and Run All. Select the environment where the requirements were installed. Run from this project directory. Cached raw files make API access unnecessary for the analysis. The notebook overwrites derived CSVs and chart files, uses seed 512, and does not modify raw input. Network access is needed only to install dependencies or refresh the snapshot.

To refresh the data, move `data/raw/` and `data/manifest.json` aside and run `python download_data.py`. A refreshed source may change results and invalidate the exact correspondence with the supplied report PDF, so rerun the notebook and export a new PDF afterward. All 26 seasons' calendars and result pages are supplied, so a sample-only mode is unnecessary. To create a new static copy after rerunning, export the notebook to HTML with `python -m jupyter nbconvert --to html F1_Final_Report.ipynb`, open that HTML in a browser and print to PDF with background graphics enabled. The supplied PDF includes all code and outputs.

## Input and output definitions
The source unit is one driver classification per Grand Prix. The key is `(season, round, driver)`. `position` is published finishing position, `grid` is the provider's starting-grid value, `status` is the source classification status, `circuit` and `constructor` retain source IDs. `race_id` joins season and round. `podium` equals 1 for positions 1–3 and 0 otherwise. RQ1 uses published results. RQ2 removes explicit non-starters and rows without a positive grid value. Retired starters remain non-podium observations. Pit-lane/zero-grid records appear separately in the sensitivity output.

`season_metrics.csv` contains raw and normalized HHI, top share, distinct successful competitors and effective competitor counts by season and level. `grid_rates.csv` and `common_circuit_rates.csv` include numerators and denominators. `adjusted_rates.csv` holds standardized probabilities and 95% intervals. `period_contrasts.csv` holds latest-minus-earliest differences in percentage points. `calendar_sensitivity.csv` contains means and 5th–95th percentiles across 500 equal-race subsamples. Those percentile ranges are sensitivity summaries, not confidence intervals. The notebook defines all methods and limitations in detail.

## Data access and licensing
Data provider: [Jolpica F1](https://api.jolpi.ca/ergast/f1/). The source is the same one proposed in A4/A5. We flatten JSON, derive variables, exclude specified RQ2 records and aggregate outcomes. The manifest provides the snapshot dates and complete request URLs.

- [Provider repository and documentation](https://github.com/jolpica/jolpica-f1)
- [Results endpoint](https://github.com/jolpica/jolpica-f1/blob/main/docs/endpoints/results.md)
- [Race calendar endpoint](https://github.com/jolpica/jolpica-f1/blob/main/docs/endpoints/races.md)
- [Rate limits](https://github.com/jolpica/jolpica-f1/blob/main/docs/rate_limits.md)
- [Terms of Use](https://github.com/jolpica/jolpica-f1/blob/main/TERMS.md)
- [CC BY-NC-SA 4.0 license deed](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- [License legal text](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en)

Jolpica data and adapted data in this project are distributed under CC BY-NC-SA 4.0. Attribute Jolpica, use the material noncommercially, identify modifications and preserve share-alike obligations. Raw source payloads contain public driver metadata that the analysis does not require. Do not infer personal ability, demographic representation, causal effects, or fan satisfaction from these descriptive outcomes.

## Related research
- Mastromarco and Runkel (2009), [Rule changes and competitive balance in Formula One motor racing](https://doi.org/10.1080/00036840701349182).
- van Kesteren and Bergkamp (2023), [Bayesian analysis of Formula One race results](https://doi.org/10.1515/jqas-2022-0021).

## Scope and review
This is an executed computational draft for the two authors' review. The A5 division of work is retained as a plan, and actual final contributions should be confirmed by the authors. The presentation uses a sports media audience and a three-minute timing target. Source records are community-maintained, period comparisons are observational, and recurring circuit IDs can contain layout changes. Read the report's limitations before using the comparisons for decisions.
