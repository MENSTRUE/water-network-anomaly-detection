# Reproducibility — Research and Inference (EN)

There are **two independent workflows**. For *inference only*, clone the repository with its three tracked `.joblib` files, verify SHA-256 and runtime compatibility, run pytest and the localhost API. For *retraining*, access the original official BattLeDIM CSVs and YAML/README, run the final Kaggle notebook, review exported metrics and compare hashes/versions; retraining is **not** necessary for the web demo.

## Recover inputs without duplicate downloads

1. Search local `D:\porto\100 day\Environment_Datasets\Day46_UsagePattern_Anomaly_WaterNetwork` and staging directories. A prior Windows scan found 2019 flow, level and pressure CSVs in two locations, but these are **not independent drive backups**.
2. Verify 10 original CSV SHA-256 from `reports/final_manifest.json` → `source_sha256_model_a` and YAML/README MD5 from [Dataset Card](dataset_card.md).
3. Check independent backup if one exists (**not verified**); then previously configured Kaggle datasets; only then Zenodo <https://doi.org/10.5281/zenodo.4017659>.
4. Do not merge/duplicate XLSX and CSV; `2018_SCADA.xlsx` duplicates the four SCADA 2018 CSV representations.

## Kaggle rerun contract

Attach `/kaggle/input/datasets/loliwibu/waterusage-anomaly-dataset` and `/kaggle/input/datasets/loliwibu/battledim-official-event-metadata`. Import [`notebooks/Day46_WaterNetwork_FINAL_Research.ipynb`](../../notebooks/Day46_WaterNetwork_FINAL_Research.ipynb), CPU, Save & Run All. Historical Kaggle log: Python **3.13.16**, scikit-learn **1.6.1**, seed **42**. Exact pip-freeze image lockfile not present. Training differences should be investigated rather than reported as success.

Model A uses three expanding chronological CV folds in 2018, 288-row gap; selects mean baseline on 2018 CV, refits on 2018, evaluates 2019 **reused exploratory**. Model B fit Jan–Jun 2018, calibrate Jul–Dec 2018, evaluate reused 2019 19 onsets, 200 circular-shift controls. Expected key reference: A 2018 CV MAE **8.062**, 2019 MAE **49.335**, R² **−2.396**; B robust **18/19**, IF **19/19** in 24h, IF p≈**0.139** from 200 shifts.

One archived final Kaggle ZIP had CRC PASS and SHA-256 `171da21a314ff8c29b9513899316f2b58f8063ce2160f3c798bb66d530c4a212` for that **specific run**, not an invariant hash of future ZIP builds (timestamps vary). No independent blind 2019 or novel-network test. Clean-machine test, dataset re-fetch at this audit and cross-platform joblib compatibility **not verified**.
