# Day 46 — Water Network Leak Detection

## Problem
Anomaly detection dari SCADA jaringan air

## Required Ground Truth
Leakage events yang selaras dengan timestamp sensor

## Dataset Storage
D:\porto\100 day\Environment_Datasets\Day46_WaterUsage_Anomaly

Dataset boleh berada pada lokasi lama yang tercatat
di docs/DATASET_REGISTRY.md.

## Dataset Gate
BLOCKED: verifikasi event leakage dan alignment SCADA

## Evaluation
Belum ditetapkan sampai audit dataset selesai.

## Training
NOT STARTED — dataset verification required.

## Data Integrity Rules
- Do not invent labels.
- Do not mix synthetic labels with real ground truth.
- Prevent train/validation/test leakage.
- Record source URL, revision, license and retrieval date.
- Do not put datasets in the Git repository.
