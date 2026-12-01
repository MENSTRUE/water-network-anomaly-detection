# Dokumentasi teknis — Bahasa Indonesia

Mulai dari [README proyek](../../README.md), lalu audit sumber data → checkpoint → metodologi → arsitektur → menjalankan aplikasi → reproduksi → pemulihan → quality gate.

1. [Dataset Card dan lisensi](dataset_card.md): DOI Zenodo, Kaggle mirror, 10 CSV, 33 event, SHA, lokasi D: dan status backup.
2. [Model Card dan registry](model_card.md): tiga file joblib, 37/74 fitur, threshold, checksum, hasil dan batasan.
3. [Metodologi](methodology.md): Model A CV-2018, Model B calibration, 2019 eksploratif dan chance baseline.
4. [Arsitektur/API](architecture.md): request/response, batas upload, validasi, keamanan.
5. [Instalasi dan inference](deployment.md): clone → pip → tests → hash → localhost → 3 CSV.
6. [Reproducibility](reproducibility.md): jalur training ulang dan perbandingan artefak.
7. [Disaster recovery](recovery.md): restore tanpa retraining, backup kedua dan drill.
8. [Audit](audit.md): matriks bukti, fitur belum teruji, risiko serta quality gate.

Kode/artefak adalah bukti, bukan narasi: [`reports/final_manifest.json`](../../reports/final_manifest.json), [`notebook final`](../../notebooks/Day46_WaterNetwork_FINAL_Research.ipynb), [`backend/app.py`](../../backend/app.py).
