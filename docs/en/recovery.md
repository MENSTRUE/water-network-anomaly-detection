# Backup & Disaster Recovery Runbook (EN)

**Goal:** restore a trusted localhost research demo and a reproducible Kaggle research environment without unnecessarily redownloading data or retraining models. Formal RTO/RPO and a **second independent backup are not verified**.

| Asset | Known primary | Independent backup |
|---|---|---|
| Source/notebook/docs and three checkpoints | GitHub repository `MENSTRUE/water-network-anomaly-detection` | Not verified |
| Reports and hash manifests | GitHub `reports/` | Not verified |
| 10 original CSVs | Windows D: environment datasets and historic Kaggle mirror | Multiple D: folders do **not** count as independent backups |
| Official metadata | Kaggle metadata mirror and Zenodo | Not verified |
| Final Kaggle artifact ZIP | historical output checksum in reproduction doc | Locally stored copy not audited |

## Restore algorithm

1. Recover repository at a trusted known-good commit; record `git rev-parse HEAD`. If GitHub is inaccessible, use a separately stored `git bundle` or mirror **only if previously created**.
2. Verify `models/*.joblib` SHA-256 against the immutable recorded hashes in [Model Card](model_card.md). Hash mismatch means **STOP**: don't deserialize or silently update manifests.
3. Set up Windows Python 3.11 and `backend/requirements.txt`, run `python -m pytest -q tests`, run the checkpoint load check, then start localhost FastAPI.
4. Inspect `GET /api/health` JSON **status=ready**. Locate three same-year official SCADA CSVs locally or in a trusted independent backup; hash-check before use. Re-download via Kaggle/Zenodo only if all trusted copies are unavailable.
5. Run a **real three-file replay**, record output/timestamps and compare model scores with notebook export if available. This end-to-end evidence has **not yet been collected** in the baseline.
6. If production access or a new checkpoint is requested, pause for a new security/ML validation process; research scores are not approved operational alerts.

## Create and verify a true independent backup

Use another physical drive or independent secured cloud location, not just a second folder on D:. Archive Git history (`git bundle create ... --all`), notebook/docs/reports/models, and optionally original CSVs according to license, storing a SHA-256 manifest. Test a restore on a **different directory or machine**. A backup is **not certified** until extraction, checksum comparisons and checkpoint-load/health smoke test pass. For dataset recovery: local → independent backup → existing Kaggle mirror → official Zenodo. Never check raw data into this repo.

**Operator checklist:** trusted commit recorded; model 3/3 hashes PASS; 8 unit tests PASS; health `ready`; real CSV replay evidenced; source/dataset license reviewed; independent backup restore tested. Unknown items must remain UNKNOWN, not be marked PASS.
