# Day 46 — research web demo

## Start

From repo root on Windows PowerShell:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\Run_Day46_Web.ps1
```

Open `http://127.0.0.1:8000` for the dashboard and `/docs` for FastAPI.

## Original checkpoint usage

- Uses `models/model_a_leakage_nowcasting.joblib`, `models/isolation_forest_detector.joblib`, and `models/robust_change_baseline_detector.joblib`, all already committed to the repository.
- Verifies hashes against `reports/final_manifest.json` and `reports/detector_artifact_manifest.json` **before** `joblib.load`.
- Requires `scikit-learn==1.6.1`, matching Kaggle training environment.
- Model A (2018-selected) is a constant-mean baseline, not a validated operational estimator.
- No raw datasets are committed. Upload *the original* `2018_` or `2019_SCADA_Flows.csv`, `SCADA_Levels.csv`, `SCADA_Pressures.csv` to the web UI. Upload three files from the **same year**, with identical timestamps and all 37 sensors.
- A run accepts 13–1200 consecutive 5-minute rows; use `Start row` to scan a different slice. First 12 readings are warm-up context.
- API remains bound to `127.0.0.1` for local evaluation; no authentication or production protections are provided. Do not expose it publicly.

## Scientific boundaries

- Flags only mean unusual SCADA changes, **not confirmed leaks**.
- Historical event-onset matching has chance-alignment caveats (Isolation Forest p≈0.139 under the 200-shift control).
- No pump/valve actuation, live SCADA connection, or third-party alert services.
- Dataset comes from simulated BattLeDIM network. Use for portfolio/research only.

## Troubleshooting

- `Checkpoint SHA-256 mismatch`: do not bypass; compare models with the final Kaggle artifacts.
- `Sensor schema mismatch`: upload original, aligned SCADA CSV files; do not upload Leakage or Demands files as sensor input.
- `Timestamp interval`: request a slice without missing five-minute readings.
- `Cannot connect`: keep PowerShell server process open and visit the local address, not a public link.
