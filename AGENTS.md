# AGENTS — Day 46 Engineering Protocol

## Context and priority

Day 46/100: BattLeDIM leakage magnitude regression (Model A) and retrospective SCADA anomaly episode matching (Model B). **Source of truth:** (1) immutable original dataset and official YAML/README; (2) `notebooks/Day46_WaterNetwork_FINAL_Research.ipynb`; (3) `reports/*.json`/CSV and three model SHA-256; (4) current backend/frontend implementation; (5) documentation. If conflict, report it explicitly rather than silently reconciling.

## Filesystem invariants

Retain root `README.md`, `AGENTS.md`, `LICENSE`, `.gitignore`, `.env.example` and `notebooks/`, `models/`, `reports/`, `assets/`, `backend/`, `frontend/`, `docs/`, `scripts/`, `tests/`. Never add raw data (`data/`, `datasets/`) to Git. No deletion or relocation of legacy docs without a replacement trace.

## Before / now / next

**Before:** Kaggle regression V5 and anomaly V6. **Now:** final notebook, research checkpoints, localhost web demo. **Next:** real CSV API replay validation, independent-network evaluation, verified second backup, code licensing decision.

## Scientific invariants

- Never claim 19/19 onset match is 100% leak accuracy or causality. 2019 reused exploratory, not blind. p(IF) ≈0.139 in 200 circular-shift controls.
- Training/calibration 2018 contain real simulated leaks; no clean normal-only assumption.
- Model A CV selects `DummyRegressor(mean)`, not a learned location-sensitive estimator. Do not select a champion using 2019.
- The official 33 onsets are evaluation metadata; never leak into detector training/features.
- Do not synthesize nonexistent observations, predictions, class labels, or training curves. Confusion matrix/per-class metrics are **not applicable** to these tasks as currently defined.

## Model and dataset safety

- Preserve 37 sensor column names/order Model A, 74 feature names/order Model B; five-minute gaps fail validation; 12 warm-up readings required.
- Check SHA-256 from `reports/final_manifest.json` and `reports/detector_artifact_manifest.json` before any trusted `joblib.load`.
- `joblib` deserialization is executable: only load trusted, reviewed source; SHA from same untrusted bundle alone does not confer security.
- Prefer local data → tested offline backup → existing Kaggle dataset → official Zenodo, **never redownload without checking**.
- License: code `LICENSE` is a placeholder; no code license grant. Confirm third-party dataset/weights rights before redistribution.

## Backend / frontend coding

- Backend: FastAPI localhost only, strict 37-column schema, finite numeric readings, consecutive 5-min timestamps, max 1200 scored-window input, upload byte caps. No actuator, live SCADA, secrets, or authentication claims.
- Frontend: plain HTML/CSS/JS, hash anchors not page routing. UI result must originate from `POST /api/analyze`, not hard-coded metric tiles. Escaped/user text via `textContent` not unsafe HTML.
- Never expose demo to Internet without a separate security review.

## Testing and documentation

- Run `python -m pytest -q tests`, real-checkpoint hash/load, health GET, and documented CSV replay test before claiming end-to-end PASS.
- Reuse **original** metrics from reports; distinguish implemented / verified / not yet tested / planned; mirror substantive docs in Indonesian and English when editing bilingual sections.
- Use real images from `assets/` only, relative links and Mermaid based on code. Avoid AI-generated screenshots presented as experimental proof.
- Maintain doc link QA, claim-evidence audit, change log. Stage only `.md` unless task explicitly requests code changes.

## Definition of done / Git hygiene

Before any change: inspect `git status`, protect dirty work, record commit SHA. After: verify links, tests relevant to touched code, and `git diff --check`. Recommend commit `docs(day46): audit provenance models inference and recovery`. **Do not commit/push unless explicitly requested.** Never rewrite research notebooks/checkpoints as a documentation side effect.
