"""BattLeDIM research demonstration API. No operational controls or leak claims."""
from __future__ import annotations

from pathlib import Path
from datetime import datetime, timezone
from functools import lru_cache
from io import BytesIO
import hashlib
import json
import math
import warnings
import zipfile

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, File, HTTPException, UploadFile, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "models"
REPORTS = ROOT / "reports"
FRONTEND = ROOT / "frontend"
NAMES = {
    "regression": "model_a_leakage_nowcasting.joblib",
    "robust": "robust_change_baseline_detector.joblib",
    "isolation": "isolation_forest_detector.joblib",
}
MAX_BYTES = 28 * 1024 * 1024
MAX_POINTS = 1200
KINDS = ("SCADA_Flows", "SCADA_Levels", "SCADA_Pressures")
app = FastAPI(title="Day 46 | Water Network Research Studio", version="1.0.0")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def expected_hashes() -> dict[str, str]:
    """Hashes from Kaggle final manifest, not derived from uploaded checkpoints."""
    path = REPORTS / "final_manifest.json"
    if not path.is_file():
        raise RuntimeError("reports/final_manifest.json is missing")
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    a = data["model_a"]["model_a_sha256"]
    bpath = REPORTS / "detector_artifact_manifest.json"
    if not bpath.is_file():
        raise RuntimeError("reports/detector_artifact_manifest.json is missing")
    b = json.loads(bpath.read_text(encoding="utf-8-sig"))
    return {
        NAMES["regression"]: a,
        NAMES["robust"]: b["robust_change_baseline"]["sha256"],
        NAMES["isolation"]: b["isolation_forest"]["sha256"],
    }


@lru_cache(maxsize=1)
def get_models():
    # joblib is unsafe with untrusted files. Verify against immutable Kaggle manifest FIRST.
    hashes = expected_hashes()
    for filename, expected in hashes.items():
        p = MODELS / filename
        if not p.is_file():
            raise RuntimeError(f"Checkpoint missing: models/{filename}")
        if sha256(p).lower() != expected.lower():
            raise RuntimeError(f"Checkpoint SHA-256 mismatch: {filename}")
    loaded = {k: joblib.load(MODELS / filename) for k, filename in NAMES.items()}
    a, robust, isolation = loaded["regression"], loaded["robust"], loaded["isolation"]
    assert a["feature_mode"] == "base", "Unsupported Model A feature mode"
    assert len(a["features"]) == 37
    assert len(robust["feature_names"]) == 74
    assert robust["feature_names"] == isolation["feature_names"]
    assert len(robust["median"]) == len(robust["scale_mad"]) == 74
    return loaded


def check_columns(raw: pd.DataFrame):
    models = get_models()
    cols = list(models["regression"]["features"])
    assert len(cols) == 37
    missing = set(cols) - set(raw.columns)
    extra = set(raw.columns) - set(cols)
    if missing or extra:
        raise ValueError(f"Sensor schema mismatch. Missing: {sorted(missing)[:8]}; extra: {sorted(extra)[:8]}")
    return raw.loc[:, cols]


def score_sensor_dataframe(raw: pd.DataFrame) -> dict:
    """Batch parity with Kaggle V6 causal feature code; Model A uses same-time readings."""
    models = get_models()
    x = check_columns(raw)
    if len(x) < 13:
        raise ValueError("At least 13 consecutive 5-minute readings are required")
    if len(x) > MAX_POINTS:
        raise ValueError(f"Maximum {MAX_POINTS} readings per request")
    if not isinstance(x.index, pd.DatetimeIndex):
        raise ValueError("Timestamp index required")
    if x.index.has_duplicates or not x.index.is_monotonic_increasing:
        raise ValueError("Timestamps must be strictly increasing")
    if not (x.index.to_series().diff().iloc[1:] == pd.Timedelta(minutes=5)).all():
        raise ValueError("Timestamps must be exactly 5 minutes apart")
    arr = x.to_numpy(dtype=float)
    if not np.isfinite(arr).all():
        raise ValueError("Sensor data must contain only finite numeric values")

    # Match V6: [37 deltas, 37 current minus prior 12-reading mean]
    delta = x.diff()
    delta.columns = [str(c) + "__delta5m" for c in x.columns]
    prior = x.shift(1).rolling(12, min_periods=12).mean()
    dev = x - prior
    dev.columns = [str(c) + "__dev_prior_hour" for c in x.columns]
    features = pd.concat([delta, dev], axis=1).iloc[12:]
    expected = list(models["isolation"]["feature_names"])
    if list(features.columns) != expected:
        raise ValueError("Detector features do not match Kaggle checkpoint")
    robust = models["robust"]
    rv = np.abs((features.to_numpy(dtype=float) - np.asarray(robust["median"])) /
                np.asarray(robust["scale_mad"]))
    robust_scores = np.max(rv, axis=1)
    iforest_scores = -models["isolation"]["model"].decision_function(features)
    a = models["regression"]
    # Current sensor values only: the selected Model A is DummyRegressor mean baseline.
    leakage = np.maximum(0, a["model"].predict(x.loc[features.index, a["features"]]))
    iso_t = float(models["isolation"]["threshold"])
    robust_t = float(robust["threshold"])
    series = []
    for i, stamp in enumerate(features.index):
        series.append({
            "timestamp": stamp.isoformat(),
            "isolation_score": float(iforest_scores[i]),
            "isolation_alert": bool(iforest_scores[i] >= iso_t),
            "robust_score": float(robust_scores[i]),
            "robust_alert": bool(robust_scores[i] >= robust_t),
            "estimated_leakage_m3h": float(leakage[i]),
        })
    return {
        "mode": "research_replay",
        "source": "user_supplied_scada",
        "observations": len(x),
        "scored_observations": len(series),
        "sensors": len(x.columns),
        "thresholds": {"isolation_forest": iso_t, "robust_baseline": robust_t},
        "counts": {"isolation_alert_points": int(np.sum(iforest_scores >= iso_t)),
                   "robust_alert_points": int(np.sum(robust_scores >= robust_t))},
        "series": series,
        "limitations": "Anomaly flags are NOT confirmed leakage. Model A has poor 2019 transfer; estimate is not operational."
    }


def parse_csv(content: bytes, kind: str) -> pd.DataFrame:
    if len(content) > MAX_BYTES:
        raise ValueError(f"{kind} CSV exceeds {MAX_BYTES // 1024 // 1024} MB limit")
    head = content.splitlines()[0].decode("utf-8-sig", errors="replace")
    sep = ";" if head.count(";") > head.count(",") else ","
    d = pd.read_csv(BytesIO(content), sep=sep, decimal="," if sep == ";" else ".", low_memory=False)
    d.columns = [str(c).strip() for c in d.columns]
    candidates = [c for c in d.columns if "time" in c.lower() or "date" in c.lower()]
    ts_col = candidates[0] if candidates else d.columns[0]
    ts = pd.to_datetime(d.pop(ts_col), errors="coerce")
    if ts.isna().any():
        raise ValueError(f"{kind}: invalid timestamps")
    for c in d.columns:
        if d[c].dtype == object:
            d[c] = pd.to_numeric(d[c].astype("string").str.strip().str.replace(",", ".", regex=False), errors="coerce")
        else:
            d[c] = pd.to_numeric(d[c], errors="coerce")
    d.index = pd.DatetimeIndex(ts.values, name="timestamp")
    d.columns = [kind + "__" + str(c) for c in d.columns]
    return d


@app.get("/api/health")
def health():
    try:
        loaded = get_models()
        return {"status": "ready", "checkpoint_verified": True, "models": list(loaded),
                "disclaimer": "Research demo only — not for operational leak management"}
    except Exception as exc:
        return {"status": "unavailable", "checkpoint_verified": False, "error": str(exc)}


@app.get("/api/info")
def info():
    loaded = get_models()
    manifest = json.loads((REPORTS / "final_manifest.json").read_text(encoding="utf-8-sig"))
    return {"sensors": loaded["regression"]["features"],
            "models": list(loaded), "model_a": manifest["model_a"],
            "model_b": manifest["model_b_2019_exploratory"],
            "chance_control": manifest["chance_alignment_control"],
            "operationally_validated": False}


@app.post("/api/analyze")
async def analyze(
    flows: UploadFile = File(...), levels: UploadFile = File(...), pressures: UploadFile = File(...),
    start_row: int = Query(0, ge=0),
    rows: int = Query(288, ge=13, le=MAX_POINTS),
):
    try:
        pieces = []
        for kind, upload in zip(KINDS, (flows, levels, pressures)):
            data = await upload.read(MAX_BYTES + 1)
            pieces.append(parse_csv(data, kind))
        if not all(p.index.equals(pieces[0].index) for p in pieces):
            raise ValueError("Flow, level and pressure CSV timestamps must align exactly")
        raw = pd.concat(pieces, axis=1)
        if start_row + rows > len(raw):
            raise ValueError(f"Requested [{start_row}:{start_row+rows}] exceeds {len(raw)} rows")
        selected = raw.iloc[start_row:start_row + rows]
        return score_sensor_dataframe(selected)
    except (ValueError, KeyError, pd.errors.ParserError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@app.get("/")
def index():
    return FileResponse(FRONTEND / "index.html")


app.mount("/static", StaticFiles(directory=FRONTEND), name="static")
