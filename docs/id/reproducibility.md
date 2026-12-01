# Reproduksibilitas Penelitian (ID)

## Dua jalur yang berbeda

**Inference tanpa retraining:** clone repo dan langsung load `models/*.joblib` sesudah SHA-256 lolos; ikuti [Deployment](deployment.md). **Retraining:** perlukan 10 CSV BattLeDIM asli, metadata YAML/README, Kaggle environment, dan notebook. Jangan menyamakan keberhasilan API dengan model sudah akurat.

## Rekonstruksi dataset tanpa unduhan ganda

1. Cek direktori lokal `D:\porto\100 day\Environment_Datasets\Day46_UsagePattern_Anomaly_WaterNetwork` dan staging yang diketahui; gunakan `Get-ChildItem`.
2. Cocokkan hash 10 CSV dengan `reports/final_manifest.json` → `source_sha256_model_a`, dan metadata MD5 dari [Dataset Card](dataset_card.md).
3. Coba backup kedua **jika benar-benar tersedia**; saat audit backup kedua belum terbukti.
4. Gunakan Kaggle input lama yang sudah ada; **hanya** unduh dari Zenodo <https://doi.org/10.5281/zenodo.4017659> jika semua salinan hilang.
5. `2018_SCADA.xlsx` merupakan duplikat 4 CSV SCADA 2018 menurut README resmi; jangan menggandakannya sebagai sampel.

## Jalur B — rerun notebook Kaggle

Attach `/kaggle/input/datasets/loliwibu/waterusage-anomaly-dataset` dan `/kaggle/input/datasets/loliwibu/battledim-official-event-metadata`. Import `notebooks/Day46_WaterNetwork_FINAL_Research.ipynb`; gunakan CPU, *Save & Run All*. Notebook menggunakan `SEED=42`, Py 3.13.16 dan scikit-learn 1.6.1 menurut run sebelumnya, sementara beberapa paket tidak dipin secara ketat. **Exact-environment lockfile belum tersedia**; hasil bit-identik tidak dijamin pada lingkungan baru.

**Audit:** 10 CSV, schema 105.120 baris/tahun, tidak ada NA pada tabel; timestamp unik tiap lima menit. Target A sum per-pipe leak; Model A 2018 chronological CV (3 fold gap 288), Model B fit Jan–Jun 2018, calibration Jul–Des, 2019 eksploratif. Jangan gunakan 2019 untuk hyperparameter choice. Output notebook: `Day46_WaterNetwork_FINAL_Research_Artifacts.zip` serta manifest dan subfolder data hasil; salinan ZIP Kaggle final pernah lulus CRC dan SHA-256 tercatat dari run historis `171da21a314ff8c29b9513899316f2b58f8063ce2160f3c798bb66d530c4a212` (hash ZIP rilis spesifik, tidak untuk semua rerun karena timestamp memengaruhi bytes).

**Bandingkan:** CV MAE Model A 8,062; 2019 MAE 49,335, R² −2,396; Model B 18/19 robust, 19/19 IF, unmatched 581/474; chance-shift p≈0,945/0,139. Gunakan toleransi numerik realistis; bila berbeda, periksa versi sklearn, urutan fitur, hash data, timezone/timestamp, random seed, dan kode notebook yang sedang dijalankan. Jangan memalsukan kesamaan metrik.

**Evidence completeness:** Python runtime Kaggle tercatat; hardware dan image Docker spesifik, exact pip freeze, pemeriksaan duplikat feature-level, dan clean-machine rerun **belum diverifikasi**. Tidak ada blind test independen. Catat `git rev-parse HEAD`, `Get-FileHash` dan versi dependencies pada rerun baru.

```powershell
# Audit lokal minimal
Get-FileHash .\models\isolation_forest_detector.joblib -Algorithm SHA256
& .\.venv\Scripts\python.exe -m pip freeze | Out-File .\dependency_snapshot_local.txt -Encoding utf8
# dependency_snapshot_local.txt lokal untuk evidence; review sebelum commit.
```
