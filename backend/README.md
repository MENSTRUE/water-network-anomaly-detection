# Backend — API Penelitian Day 46

Implementasi **FastAPI** di [`app.py`](app.py). Dependensi [`requirements.txt`](requirements.txt) mem-pin `scikit-learn==1.6.1` agar deserialisasi tiga checkpoint sesuai lingkungan penelitian. Tidak ada database atau penyimpanan upload permanen yang sengaja dibangun.

**Runtime:** `python -m uvicorn app:app --app-dir backend --host 127.0.0.1 --port 8000` dari root. Untuk memverifikasi, `python -m pytest -q tests`; pada Windows sebelumnya **8 tes PASS**, tetapi fixture memakai model palsu (tidak membuktikan kualitas prediksi). `get_models()` memeriksa SHA di dua manifest `reports/` sebelum joblib load. Gunakan trusted commit karena joblib bisa mengeksekusi kode.

**Kontrak:** `GET /` HTML; `/static/*` CSS/JS; `GET /api/health` (`status`, `checkpoint_verified`); `GET /api/info` (schema 37 sensor + metrik historis); `POST /api/analyze?start_row=0&rows=288` multipart `flows`,`levels`,`pressures`, 13–1200 pembacaan; tiga CSV maksimal 28 MiB per file. File diparse utuh sebelum diiris; index file harus identik, lima menit kontinu, 37 kolom sesuai checkpoint, nilai finite. HTTP 422 untuk input salah; HTTP 503 untuk beberapa kesalahan runtime; health HTTP 200 bisa berstatus `unavailable` di body.

**Alur inferensi:** Model A 37 pembacaan current → DummyRegressor; robust/IF 74 fitur kausal (37 delta + 37 selisih dari rerata 12 pembacaan sebelumnya), warmup 12 baris; output `series`, threshold, alert-point count dan `limitations`. Anomali bukan kebocoran terkonfirmasi. Tidak ada pump controls, live SCADA, login, rate limit, TLS atau public deployment.

**Troubleshoot:** checksum mismatch → hentikan dan ambil ulang file dari commit tepercaya; 422 → cocokkan timestamp/tiga CSV/sensor; import error → install `requirements.txt`; port busy → matikan proses lama. Detail: [Architecture](../docs/id/architecture.md), [Deployment](../docs/id/deployment.md), [Model Card](../docs/id/model_card.md).
