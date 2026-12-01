# Dataset Card — BattLeDIM/L-TOWN (EN)

## Identity, licensing and provenance

The original source is *Dataset of BattLeDIM: Battle of the Leakage Detection and Isolation Methods*, Zenodo record **4017659** (2020), DOI <https://doi.org/10.5281/zenodo.4017659>. The historical Kaggle working copies are `/kaggle/input/datasets/loliwibu/waterusage-anomaly-dataset` (CSV) and `/kaggle/input/datasets/loliwibu/battledim-official-event-metadata` (official YAML and README). Kaggle is a **working mirror**, not the original publisher. NLM's catalog records the dataset as **CC BY 4.0**; confirm the current Zenodo record and attribution requirements before redistributing original or derived artifacts. Project code has **no selected license** (`LICENSE` placeholder), which is separate from the dataset license. Exact download date, Kaggle mirror version, checkpoint redistribution permission: **not yet verified**.

## Exact dataset and target

10 CSVs: for each year **2018 and 2019**, `Leakages` (14/23 numeric pipe columns), `SCADA_Flows` (3), `SCADA_Levels` (1), `SCADA_Pressures` (33), and `SCADA_Demands` (82). Each has **105,120 aligned 5-minute timestamps**; file-column inventory and missing fraction (zero in historical audit) are in [`source_schema_audit.csv`](../../reports/source_schema_audit.csv). 37 SCADA channels (flow/level/pressure) are the actual final model inputs. Demands CSVs are audited but not trained as final features. Model A's target is the **per-timestamp sum of original leakage-pipe values in m³/h**, never a predictor. Model B uses no leak labels for training/threshold selection.

The configuration YAML has **33 official leak events**: 14 starting 2018 and 19 starting 2019, abrupt and incipient. These are retrospective *event-onset reference* annotations, not a validated binary classification label at every sample. The 2018 XLSX duplicates the four SCADA 2018 CSVs; do not count as new independent observations.

Verified metadata MD5: YAML `48486401f5b4d0447023f5ce5d242c52`, README `7ad5cdc2eebfe78197a3412e80d07ddc`. Exact SHA-256 for all ten source CSVs: [`final_manifest.json`](../../reports/final_manifest.json) → `source_sha256_model_a`.

## Storage locations and backups

- **Source:** <https://zenodo.org/records/4017659>.
- **Kaggle working datasets:** paths above (availability/access not independently guaranteed).
- **Previously observed Windows local directory:** `D:\porto\100 day\Environment_Datasets\Day46_UsagePattern_Anomaly_WaterNetwork\` (the three 2019 sensor CSVs were found there); duplicates exist in `D:\porto\100 day\Environment_Datasets\_Kaggle_Ready_Day46_47\Full_Staging_20261126_082127\...`.
- **Second independent offline/cloud backup:** **not verified**. Multiple directories on the same D: drive are not independent backups.
- Legacy `docs/DATASET_REGISTRY.md` and `DATASET_PATHS.txt` refer to LeakDB and `NOT_VERIFIED`; preserve them as historical inventory, do not confuse them with this completed BattLeDIM experiment.

## Restore without redundant downloads

First scan local datasets; compute `Get-FileHash -Algorithm SHA256` and compare against manifest. Then inspect independent backups **if any**; then existing Kaggle datasets; only then redownload from Zenodo. Keep raw datasets outside Git. Inspect duplicate timestamps, five-minute continuity, and exact feature schema. Dataset-level row duplicates or leakage contamination beyond reported schema checks have **not been independently audited**.

## Splits and scientific risks

Model A: 2018 expanding chronological CV with 288-row purge gap, 2019 only exploratory reuse. Model B: fit Jan–Jun 2018 (52,116 feature rows), calibrate Jul–Dec 2018 (52,992), evaluate 2019 (105,108). The calibration reference **contains simulated leaks**; existing leaks overlap later event onset windows. The 2019 set was inspected in previous project versions, so it is **not blind**.

References: [Zenodo](https://doi.org/10.5281/zenodo.4017659) · [NLM rights catalog](https://datasetcatalog.nlm.nih.gov/dataset?q=0002055718) · [original source hashes](../../reports/final_manifest.json).
