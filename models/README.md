# Model Registry — 3 Checkpoint Penelitian

Semua `.joblib` ada di direktori ini **di repository Git**; file tersebut bukan model yang wajib dilatih ulang setiap kali membuka UI. `joblib.load` hanya boleh setelah memverifikasi sumber tepercaya dan SHA-256 yang tercatat dalam `reports/final_manifest.json` / `reports/detector_artifact_manifest.json`. **Sumber model yang tepat:** [direktori GitHub](https://github.com/MENSTRUE/water-network-anomaly-detection/tree/main/models), bukan URL file tebakan.

| Nama | Fungsi | Preprocessing | SHA-256 |
|---|---|---|---|
| `model_a_leakage_nowcasting.joblib` | Baseline `DummyRegressor(mean)` total leak m³/h | 37 sensor current | `fd1b4ab1adfa37c8a67947a058f708c423b6fff826338847afc330bfc3dbbf4f` |
| `robust_change_baseline_detector.joblib` | Max median/MAD z-score | 74 fitur kausal; threshold dari 2018 | `bdf2fb40d6ac30897afc90b28661ee55d88214e30929095eef82b800b60c8ece` |
| `isolation_forest_detector.joblib` | Isolation Forest (sklearn 1.6.1) | 74 fitur, scaler, threshold kalibrasi | `14100c2ab07f1d0dbaf32dd58ecbf04fa4d6aac12debc9f83cc40f164901d95d` |

Model A CV MAE 8,062 pada 2018 tetapi MAE 2019 49,335, R² −2,396. Model B pencocokan 18/19 robust, 19/19 IF dalam 24 jam, IF p kontrol 200 shift ≈0,139 (tidak kuat). Tanpa validasi lapangan; model bukan sistem deteksi leak yang akurat secara operasional. Checkpoint public Git, **izin redistribusi bobot belum disimpulkan** karena `LICENSE` proyek placeholder. Baca [Model Card](../docs/id/model_card.md) untuk input/output lengkap, arsitektur, panjang data, ukuran, threshold, hyperparameter dan batasan.
