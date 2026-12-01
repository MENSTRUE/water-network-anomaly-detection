# Notebook Penelitian — Eksekusi Ulang

Notebook utama yang tersedia: [`Day46_WaterNetwork_FINAL_Research.ipynb`](Day46_WaterNetwork_FINAL_Research.ipynb). Ini menggabungkan eksperimen V5 Model A regression dan V6 Model B anomaly + chance alignment; **tidak mengganti dataset**. Metrik yang dipublikasikan berasal dari eksekusi historis Kaggle dan artefak `reports/`.

**Sebelum run:** cocokkan source SHA semua 10 CSV via `reports/final_manifest.json`; pasang Kaggle Inputs `/kaggle/input/datasets/loliwibu/waterusage-anomaly-dataset` dan `/kaggle/input/datasets/loliwibu/battledim-official-event-metadata`. Notebook memakai Python Kaggle 3.13.16/sklearn 1.6.1 dan seed 42 menurut log sebelumnya. CPU; Run All. Output `Day46_WaterNetwork_FINAL_Research_Artifacts.zip` dan manifest. ZIP dari **satu run sebelumnya** SHA-256 `171da21a314ff8c29b9513899316f2b58f8063ce2160f3c798bb66d530c4a212`; rerun tidak wajib hash ZIP identik.

**Pemilihan:** Model A 2018 chronological expanding CV dengan gap 288, mean baseline terpilih; full 2018 refit, 2019 exploratory. Model B train Jan–Jun 2018, kalibrasi Jul–Des, uji eksploratif 2019 19 onset, control 200 shift. Jangan tuning terhadap 2019. **Bukan blind test**, bukan klasifikasi label biner. Tautan hasil: [Methodology](../docs/id/methodology.md), [Reproducibility](../docs/id/reproducibility.md), [Dataset Card](../docs/id/dataset_card.md).
