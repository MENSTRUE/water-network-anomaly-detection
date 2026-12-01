# Architecture and API Contract (EN)

The implementation is a **local FastAPI service with static HTML/CSS/JS**; there is no database, external telemetry, user auth, cloud deployment or live plant control.

```mermaid
flowchart LR
  U[Browser: three same-year SCADA CSV files] --> P[POST /api/analyze]
  P --> V[FastAPI parse/validate, slice 13–1200 readings]
  V --> A[37 sensors → Model A mean baseline]
  V --> B[74 causal change features → robust + Isolation Forest]
  H[reports JSON manifests] --> M[SHA256 check then trusted joblib.load]
  M --> A
  M --> B
  A --> J[JSON: series, thresholds, counts]
  B --> J
  J --> C[Client chart and table]
```

**Endpoints:** `GET /` serves `frontend/index.html`; `/static/*` serves CSS/JS; `GET /api/health` returns `status` (ready/unavailable), `checkpoint_verified`, models and disclaimer; note it can return HTTP **200 with `status='unavailable'`**. `GET /api/info` describes 37 sensors, model results and `operationally_validated=false`. `POST /api/analyze?start_row=0&rows=288` expects multipart fields `flows`, `levels`, `pressures`; query `start_row≥0`, `13≤rows≤1200`. `/docs` is framework Swagger UI.

Each CSV is parsed **in full**, bounded by **28 MiB/file**; only *then* is the desired slice selected. All timestamps must align across three files, be unique/increasing and 5 min apart. Exactly 37 finite numeric sensor values per row must match checkpoint column names and order. The first 12 requested readings warm up the previous-hour features; `scored_observations=rows-12`.

Response JSON includes `mode`, `source`, `observations`, `scored_observations`, `sensors`, `thresholds`, `counts` and `series[]` of `timestamp`, `isolation_score`, `isolation_alert`, `robust_score`, `robust_alert`, `estimated_leakage_m3h`, plus `limitations`. 422 means input error; 503 means selected runtime failures. The frontend links `#dashboard`, `#replay`, `#method` are **anchor navigation, not separate pages**. Static dashboard headline metrics derive from research reports and are not live inference output; new inferencing populates a separate results section.

**Safety:** localhost `127.0.0.1` binding; no TLS/auth/rate limiting or data-retention policy review. Do not expose publicly. `joblib.load` may execute untrusted code; model hashes match local manifests but source/commit trust remains essential. Backend implementation: [`app.py`](../../backend/app.py); frontend: [`index.html`](../../frontend/index.html), [`app.js`](../../frontend/app.js). Local log previously showed health and static content HTTP 200, 8 unit tests (mocking model objects), and real-checkpoint hash load PASS; **actual original CSV upload/inference output has not been evidenced**.
