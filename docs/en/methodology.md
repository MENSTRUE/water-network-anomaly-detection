# Methodology, Experiments and Evaluation (EN)

**Two distinct problems:** (A) total simulated leakage volume regression/nowcasting, (B) sensor-change anomaly scoring and temporal onset alignment. Data: ten original BattLeDIM CSVs across 2018/2019, 105,120 five-minute timestamps/year; leakage target never appears as a feature. Official YAML provides **33 onsets** (14 in 2018, 19 in 2019), reserved for retrospective Model B event matching. Some reference 2018 data already contains leaks; overlapping events are possible.

## A: Regression nowcasting

Candidate base = 37 current sensors; temporal candidate = 37 current + 37 × lag(1,12,288) + 37 previous-hour mean + 4 calendar cyclical features = **189**. First 288 rows of each year are excluded (104,832 model evaluation rows/year). Three chronological expanding CV folds in 2018 with **288-row purge gap** compare mean baseline, Ridge current/temporal (alpha=1000), HGB current/temporal (180 iterations, LR .05, 17 leaves, max depth 5, leaf min 150, L2 15). Mean baseline wins on 2018 CV: **MAE 8.062** vs temporal HGB **8.861**, HGB current **9.822**, Ridge current **13.612**, Ridge temporal **13.971**. Refit full 2018; evaluate **reused exploratory** 2019 without selecting on it. Selected model yields 2019 **MAE 49.335 m³/h**, **R² −2.396**; year-wide target means 2018 **25.524** vs 2019 **74.651** m³/h (≈2.925× shift).

## B: Anomaly detection

37 input channels → 37 five-minute first differences + 37 current-minus-previous-hour means = **74** features. Fit Jan–Jun 2018 **52,116** rows, calibrate Jul–Dec **52,992**, evaluate reused-2019 **105,108**. Robust score: maximum absolute (feature-median)/(max(1.4826·MAD,1e−6)); extreme threshold ≈120000 because near-zero MAD channels. IF Pipeline: median imputation, standard scaling and 150-tree Isolation Forest with `max_samples=2048`, `contamination=auto`, `random_state=42`, score `-decision_function`. Threshold fixed at calibration percentile 99, not chosen using onset labels.

Group successive alerts into episodes when separation ≤6h. Each episode may match one event start within [onset, onset+24h]. Robust **18/19** match, 7.625h median delay, **581** unmatched episodes; IF **19/19**, 9.5h delay, **474** unmatched. A time coincidence is **not** proof of leak causation and an unmatched episode is **not** a verified false alarm.

The 200 whole-day circular-shift control keeps alert frequency but disrupts onset alignment: robust null mean **18.57**, empirical p≈**0.945**; IF null mean **17.215**, p≈**0.139**. Periodicity remains a limitation. These findings **do not establish** significance or deployment readiness. No blind 2019 results, calibrated leak probabilities, per-class confusion matrix, or independent test network.

Evidence: [`model_a_summary.json`](../../reports/model_a_summary.json), [`model_a_2018_model_selection.csv`](../../reports/model_a_2018_model_selection.csv), [`event_matching_summary.csv`](../../reports/event_matching_summary.csv), [`chance_alignment_control_summary.csv`](../../reports/chance_alignment_control_summary.csv), [final notebook](../../notebooks/Day46_WaterNetwork_FINAL_Research.ipynb).
