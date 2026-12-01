# Model Card dan Registri Checkpoint (ID)

**Model tidak dipakai untuk mengambil tindakan operasional.** Sumber metrik: `reports/` dan notebook final; rekaman simulasi BattLeDIM 2018/2019.

## Daftar checkpoint (tersedia publik dalam Git repo)

| ID / file | Arsitektur/tugas | Input / output | Byte | SHA-256 |
|---|---|---|---:|---|
| A `models/model_a_leakage_nowcasting.joblib` | `DummyRegressor(mean)`, estimasi total kebocoran m³/h | 37 sensor same-time → estimasi nonnegatif | 764 | `fd1b4ab1adfa37c8a67947a058f708c423b6fff826338847afc330bfc3dbbf4f` |
| B1 `models/robust_change_baseline_detector.joblib` | max absolut robust z (median/MAD), skor perubahan | 74 fitur → skor, alarm jika `>=120000.00000000455` | 1.539 | `bdf2fb40d6ac30897afc90b28661ee55d88214e30929095eef82b800b60c8ece` |
| B2 `models/isolation_forest_detector.joblib` | `Pipeline(SimpleImputer,StandardScaler,IsolationForest)` | 74 fitur → −decision_function, alarm jika `>=0.12105465213349516` | 1.547.622 | `14100c2ab07f1d0dbaf32dd58ecbf04fa4d6aac12debc9f83cc40f164901d95d` |

Hash dari [`reports/final_manifest.json`](../../reports/final_manifest.json), [`reports/detector_artifact_manifest.json`](../../reports/detector_artifact_manifest.json). Manifest hash **di repositori yang sama** bukan substitusi untuk provenance repo/commit yang terpercaya. `joblib` bisa mengeksekusi kode Python pada deserialisasi; **jangan load model dari pengguna tak dikenal**.

## Kontrak preprocessing dan pembagian

- Model A final memakai tepat 37 nama kolom terurut seperti `checkpoint['features']`: prefix `SCADA_Flows__`, `SCADA_Levels__`, `SCADA_Pressures__`. Pemilihan 2018 CV menghasilkan `feature_mode='base'`; meskipun notebook mengevaluasi kandidat temporal 189 fitur, **checkpoint terpilih tidak memakai 189 fitur tersebut**.
- Model B menghitung 37 `x.diff()` (delta lima menit) diikuti 37 `x - x.shift(1).rolling(12).mean()`; urutan fitur wajib mengikuti `checkpoint['feature_names']`. 12 pembacaan pertama adalah warmup, mulai baca ke-13.
- Validasi API: ke-37 sensor tepat, angka finite, timestamp naik unik dan berjarak lima menit, 13–1200 pembacaan, tiga CSV flow/level/pressure dengan index identik. Tidak memakai `Leakages.csv` saat inferensi.
- Parameter IF: `n_estimators=150`, `max_samples=2048`, `contamination='auto'`, `random_state=42`, `n_jobs=-1`; threshold persentil 99 pada kalibrasi Jul–Des 2018, bukan label kejadian.
- Versi scikit-learn **1.6.1** dari Kaggle; Windows web demo pernah menggunakan Python 3.11, Kaggle run mencatat Python 3.13.16. Eksekusi lintas versi Python perlu diuji; `backend/requirements.txt` mem-pin scikit-learn, beberapa dependency lain menggunakan rentang.

## Kinerja: model selection ≠ generalisasi

| Evaluasi | Hasil |
|---|---|
| A: MAE CV chronological-2018 | 8,062 m³/h (baseline mean menang); model HGB temporal CV MAE 8,861 |
| A: 2019 eksploratif | MAE 49,335 m³/h, RMSE 58,571, R² −2,396, bias −49,196 m³/h; tidak blind |
| B1: 2019 onset match | 18/19 dalam 24 jam, median 7,625 jam, 581 episode tidak cocok |
| B2: 2019 onset match | 19/19 dalam 24 jam, median 9,5 jam, 474 episode tidak cocok |
| Kontrol circular-shift 200 | B1 p≈0,945; B2 p≈0,139; **bukan bukti unggul signifikan** |

Tidak ada kalibrasi probabilitas kebocoran, confidence interval, precision/recall event yang dapat dipercaya, metrik per kelas, confusion matrix, atau independent external test. Ini **tidak berlaku / belum dievaluasi**, bukan nilai nol.

## Unduh tanpa training ulang

```powershell
 git clone https://github.com/MENSTRUE/water-network-anomaly-detection.git
 cd water-network-anomaly-detection
 Get-FileHash .\models\model_a_leakage_nowcasting.joblib -Algorithm SHA256
 Get-FileHash .\models
obust_change_baseline_detector.joblib -Algorithm SHA256
 Get-FileHash .\models\isolation_forest_detector.joblib -Algorithm SHA256
```

Ketiga file ada langsung di Git. URL tautan sumber tepercaya: [`models/`](../../models/) di repository **commit tepercaya**, bukan URL mirror tebakan. Untuk menghindari kerusakan, clone repo seluruhnya ketimbang copy-paste binary. Pemeriksaan otomatis saat `get_models()` dilakukan sebelum deserialisasi. Contoh inferensi nyata: [Deployment](deployment.md). Tidak perlu model registry eksternal / Kaggle ZIP ketika ketiga file Git sudah valid.

## Intended use & pembatasan

Riset, pengujian historical replay, pendidikan, audit model. **Dilarang mengklaim** alarm leak nyata, akurasi 100%, deteksi pipe ID, monitoring live, atau keputusan keselamatan. Perbaikan memerlukan jaringan independen, validasi beban alarm, baseline kebetulan, SOP dan persetujuan operasional. Status bobot `PUBLIK` di Git; **izin lisensi reuse checkpoint belum dipastikan** mengingat `LICENSE` proyek placeholder.
