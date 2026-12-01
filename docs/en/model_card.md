# Model Cards and Checkpoint Registry (EN)

All three checked-in `.joblib` artifacts are **research checkpoints**, not approved live water-network alert systems. Obtain them by cloning the [public Git repository](https://github.com/MENSTRUE/water-network-anomaly-detection) at a trusted commit; no external model download or retraining is necessary for local inference. Code/weights license reuse **not confirmed** (`LICENSE` placeholder).

| Model/file | Actual architecture | Input/output and threshold | Bytes | SHA-256 |
|---|---|---|---:|---|
| Model A `models/model_a_leakage_nowcasting.joblib` | `DummyRegressor(strategy='mean')`, 2018-CV selection | 37 same-time sensors → constant-like nonnegative total leak m³/h | 764 | `fd1b4ab1adfa37c8a67947a058f708c423b6fff826338847afc330bfc3dbbf4f` |
| B1 `models/robust_change_baseline_detector.joblib` | maximum absolute median/MAD z-change | 74 causal features → score and alert at ≥`120000.00000000455` | 1539 | `bdf2fb40d6ac30897afc90b28661ee55d88214e30929095eef82b800b60c8ece` |
| B2 `models/isolation_forest_detector.joblib` | `SimpleImputer(median)` → `StandardScaler` → IF (150 trees, max_samples=2048, contamination=auto, seed=42) | 74 features → **−decision_function**, alert at ≥`0.12105465213349516` | 1547622 | `14100c2ab07f1d0dbaf32dd58ecbf04fa4d6aac12debc9f83cc40f164901d95d` |

Source SHA manifests: [`final_manifest.json`](../../reports/final_manifest.json) and [`detector_artifact_manifest.json`](../../reports/detector_artifact_manifest.json). The web backend checks hashes **before** deserializing; do not load untrusted joblib. Hashes within the same untrusted repository are insufficient without trusting the commit and source.

## Preprocessing/inference contract

37 input channels exactly in checkpoint order (`SCADA_Flows__*`, `SCADA_Levels__*`, `SCADA_Pressures__*`); finite values, unique ascending timestamps spaced by 5 min, three aligned same-year CSVs. Model A's *selected* `feature_mode='base'` uses 37 current readings, **not** the 189 temporal candidate features assessed in the notebook. Both B models use 37 deltas (`x.diff()`) plus 37 differences from the **previous** 12-reading mean (`x - x.shift(1).rolling(12).mean()`); first 12 readings are warmup. Thresholds come from 99th percentile of Jul–Dec 2018 scores; event labels are not used to train or tune. At least 13 and at most 1200 readings per query; input file cap 28 MiB each.

## Outcomes and model risks

Model A: 2018 chronological CV MAE **8.062 m³/h**; reused-2019 MAE **49.335**, RMSE **58.571**, R² **−2.396**, mean bias **−49.196** m³/h. Large distribution shift means Model A cannot be trusted for unseen network leakage magnitude.

B1/B2 retrospective 2019 event-onset 24h matches: **18/19** vs **19/19**, median matched delay 7.625h vs 9.5h, unmatched episodes 581 vs 474. Under 200 whole-day circular shifts, empirical p B1≈0.945, B2≈0.139: **no convincing superiority versus temporal coincidence**. Unmatched episodes are not confirmed false positives. Not blind; overlapping leaks; no pipe localization, no calibrated probability, no external network or field metrics, no classification confusion matrix/per-class metrics.

Training Kaggle run recorded Python 3.13.16 and sklearn 1.6.1; local Windows demo ran Python 3.11 and sklearn 1.6.1. The backend requires original checkpoint feature order and performs hash checks. Running code: [Deployment](deployment.md). Intended use: research, portfolio replay and reproducibility only.
