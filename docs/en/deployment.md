# Local Installation, Inference and Readiness (EN)

**Status:** a local Windows research demo previously started successfully, with **8 passing unit tests** and all three real checkpoint hashes/loading verified. A clean-machine reproduction, real CSV end-to-end API response and production deployment remain **unverified**.

## Inference without retraining (Windows PowerShell)

```powershell
git clone https://github.com/MENSTRUE/water-network-anomaly-detection.git
cd water-network-anomaly-detection
py -3.11 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r backend
equirements.txt
& .\.venv\Scripts\python.exe -m pytest -q tests
& .\.venv\Scripts\python.exe -c "import sys;sys.path.insert(0,'backend');from app import get_models;print(list(get_models()))"
& .\.venv\Scripts\python.exe -m uvicorn app:app --app-dir backend --host 127.0.0.1 --port 8000
```

Use `http://127.0.0.1:8000/`, `/docs`, and `GET /api/health` requiring `status='ready'`. Select exactly three original same-year CSVs (`YYYY_SCADA_Flows.csv`, `YYYY_SCADA_Levels.csv`, `YYYY_SCADA_Pressures.csv`), default start row 0, readings 288 (13–1200 accepted), click **Run checkpoint inference**. Do not upload leakage/demand CSVs as sensor input. Code reads full CSV under a **28 MiB/file** limit before applying start-row/reading window.

Both model sources and SHA-256 manifests are checked into the repository. Clone from a **trusted commit** and verify SHA in [Model Card](model_card.md) before `joblib.load`. Model A is a nearly constant baseline and Model B returns anomaly flags, **not confirmed leaks**. No retraining, dataset redownload or external model registry is required to start the UI.

Dependencies: `backend/requirements.txt` (Python 3.11 observed locally, scikit-learn==1.6.1; Kaggle was Python 3.13.16). The existing launcher `scripts/Run_Day46_Web.ps1` installs dependencies **only if `.venv` is absent**; if an existing venv is incomplete, run pip install explicitly. The `.env.example` value `DATASET_ROOT` is not used by `backend/app.py` at present. No npm build pipeline.

**Security and non-goals:** keep localhost bound, do not use on live SCADA or manipulate actuators. No login, TLS, rate limiting, incident-response rules, field validation or continuous monitoring. Audit uploads and dependencies before any public deployment. Inference correctness on real original CSVs remains a distinct, uncompleted acceptance test.
