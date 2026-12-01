# Technical Documentation — English

Start with the [project overview](../../README.md) (primarily Indonesian). This index provides English pages with the same audited evidence and workflows as the Indonesian documentation:

1. [Dataset card](dataset_card.md): official DOI, ten CSVs, 33 events, license, checksums, locations, recovery priority.
2. [Model card](model_card.md): three checkpoint files, feature contracts, thresholds, metrics, and restrictions.
3. [Methodology and evaluation](methodology.md): CV selection, chronological split, chance-alignment control, limitations.
4. [Architecture/API](architecture.md): request/response schema, endpoint map, safety.
5. [Deployment and inference](deployment.md): clone, setup, tests, trusted hash validation, CSV replay.
6. [Reproducibility](reproducibility.md): inference-only and notebook rerun paths.
7. [Backup & disaster recovery](recovery.md): integrity-first restoration.
8. [Evidence & QA audit](audit.md): verified, unknown, not implemented.

Authoritative evidence: [`reports/final_manifest.json`](../../reports/final_manifest.json), [`notebook`](../../notebooks/Day46_WaterNetwork_FINAL_Research.ipynb), [`backend/app.py`](../../backend/app.py). **No independent 2019 blind test or production validation exists.**
