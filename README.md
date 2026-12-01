# Water Network Anomaly Detection

**Day 46 / 100 — Machine Learning Research Portfolio**

A reproducible investigation of water network anomalies using
the official BattLeDIM dataset, SCADA sensor readings, leakage
magnitude regression, and event-onset evaluation.

## Project Overview

This project investigates two independent machine learning tasks:

**Model A — Leakage Magnitude Regression**
- Estimates total simulated leakage flow (m³/h)
- Uses current and historical SCADA measurements
- Compares regression baselines and ML candidates
- Selects the model using chronological 2018 validation

**Model B — SCADA Anomaly Detection**
- Uses 37 flow, pressure, and level sensors
- Compares robust statistical change detection and Isolation Forest
- Evaluates alarm episodes against official leak-onset timestamps
- Includes a 200-shift chance-alignment control experiment

The two tasks are evaluated separately.

## Dataset

Source: BattLeDIM (L-TOWN benchmark)

Official source:
https://doi.org/10.5281/zenodo.4017659

Data:
- 2018 and 2019 SCADA readings
- Flow, pressure, level, and demand measurements
- Original per-pipe leakage measurements
- Official metadata describing 33 leak events

The original datasets are not redistributed in this repository.

## Results

### Model A

The model selected using 2018 chronological cross-validation
was a mean regression baseline.

| Metric | Result |
|---|---:|
| 2018 CV MAE | 8.062 m³/h |
| 2019 exploratory MAE | 49.335 m³/h |
| 2019 exploratory R² | -2.396 |

The substantial 2018-to-2019 distribution shift limits
the model's ability to generalize.

### Model B

| Metric | Robust baseline | Isolation Forest |
|---|---:|---:|
| 2019 onsets matched within 24h | 18/19 | 19/19 |
| Median matched delay | 7.625 h | 9.5 h |
| Unmatched alarm episodes | 581 | 474 |

**Important:** The event-onset hit fraction is not leak-detection
accuracy or validated event recall. Temporal coincidence does
not establish that an alarm was caused by a leak.

### Chance-Alignment Control

A control experiment circularly shifted alarm readings across
200 trials.

| Detector | Empirical p-value |
|---|---:|
| Robust statistical baseline | 0.945 |
| Isolation Forest | 0.139 |

The observed event matching does not establish convincing
superiority over chance alignment under this diagnostic.

## Repository Structure

- `notebooks/` — final Kaggle research notebook
- `models/` — saved research checkpoints
- `reports/` — evaluation metrics, manifests and audits
- `assets/` — research visualizations
- `docs/` — dataset documentation
- `scripts/` — supporting scripts
- `backend/` — reserved for future API work
- `frontend/` — reserved for future user interface work

## Reproduction

1. Obtain the original BattLeDIM data from the official source.
2. Attach the dataset and official event metadata in Kaggle.
3. Open `notebooks/Day46_WaterNetwork_FINAL_Research.ipynb`.
4. Execute all notebook cells.
5. Inspect the exported results and research limitations.

The notebook was evaluated using Kaggle CPU.

## Limitations

- The source is a simulated network benchmark.
- The 2018 reference period contains leakage events.
- The 2019 data had been examined during previous experiments.
- The event-matching evaluation is not a new blind test.
- Many alarm episodes remain unmatched.
- There is no independent new-network validation.
- The research models are not operationally deployment-ready.

## Research Status

**Research notebook completed.**

The models are intended for reproducible experiments and
portfolio demonstration, not operational water-network control.

## Author

MENSTRUE

Part of the 100 Days of Projects machine learning portfolio.
