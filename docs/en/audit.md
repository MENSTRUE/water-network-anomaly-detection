# Evidence and Quality Gate Audit (EN)

Snapshot audited: `main` commit **`bf406dedd1e91db642da0c07f39f14e5da1d96d4`**, 2026-12-01. Standard: [`MENSTRUE/documentation` master prompt](https://github.com/MENSTRUE/documentation/blob/main/prompts/MASTER_PROMPT_DOKUMENTASI.md). Code, reports, project tree and supplied Windows startup log were reviewed; no new Kaggle training or clean-machine execution was run for this documentation change.

| Claim | Source | Status | Qualification |
|---|---|---|---|
| 10 original source CSVs, each 105,120 rows/year | `reports/source_schema_audit.csv` | PASS historical log | Raw dataset wasn't independently re-opened for this audit |
| 33 official onsets | `reports/official_33_leak_events.csv`, notebook MD5 verification | PASS historical log | 2018 contains ongoing leaks |
| Model A is 2018-selected mean baseline | `reports/model_a_summary.json`, checkpoint metadata | PASS | 2019 transfer poor |
| Model B IF 19/19 temporal onset matches | `event_matching_summary.csv` | PASS **as retrospective matches only** | Not accuracy or causality |
| 200 shifted alarm controls | `chance_alignment_control_summary.csv` | PASS | IF p≈0.139 not strong evidence |
| Three models tracked in Git | `models/` plus manifests | PASS available; previously runtime hash verified | Trust in commit/source required for joblib |
| Local UI/API | `backend/app.py`, `frontend/`; HTTP 200 log | PASS historical | Localhost, research only |
| 8 unit tests | `tests/test_logic.py`, previous log | PASS historical | Tests use fake-model fixtures |
| Real original CSV end-to-end `/api/analyze` | Implemented code | UNKNOWN | Need recorded response + parity with notebook |
| Dataset license | NLM catalog reports CC BY 4.0 | Indicated by reliable catalog | Verify redistribution scope/attribution |
| Project code license | `LICENSE` says not selected | FAIL for explicit grant | Select license before external reuse |
| Independent backup and restore drill | no evidence | UNKNOWN | Major recovery risk |
| Production deployment | no external service/auth/field test | NOT IMPLEMENTED | Do not claim ready |

**Documentation drift:** legacy `docs/DATASET_REGISTRY.md`/`DATASET_PATHS.txt` still say `NOT_VERIFIED` about mixed historical LeakDB staging; preserved but superseded for final BattLeDIM study by the dataset card and `reports/final_manifest.json`. Model A's current checkpoint is a constant-like baseline, and hash sidebar anchors are not page routing. Repo `LICENSE` is a placeholder. Dashboard screenshots currently tracked in assets do not, by themselves, prove CSV inference succeeded.

**QA release gates:** internal relative links checked against audited Git tree and newly authored files; the main README images link to existing assets only; model values match report JSON/CSV; source code, binary model, raw dataset and notebook are not modified in the documentation release. External link availability cannot be guaranteed permanently. Priority gaps: real CSV replay evidence, a verified independent backup/restore drill, code license resolution, clean environment reproducibility.
