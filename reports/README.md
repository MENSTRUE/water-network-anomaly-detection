# Reports — Evidence Register

File `reports/` adalah bukti metrik utama, **bukan** angka di dashboard yang dihitung ulang. `final_manifest.json`: source SHA-256 10 CSV, ringkasan model A/B dan chance alignment. `source_schema_audit.csv`: baris/kolom/missing-rate; `target_shift_audit.csv`: shift target. `model_a_summary.json`, `model_a_2018_model_selection.csv`, `model_a_2019_exploratory_all_candidates.csv`: baseline, kandidat CV dan 2019 exploratory. `official_33_leak_events.csv`: annotation onsets; `event_matching_summary.csv`, `chance_alignment_control_{summary,200_shifts}.csv`: evaluasi B. `threshold_calibration.json`, `detector_artifact_manifest.json`, `research_verdict.json`: threshold, checkpoint integrity, batas klaim.

**Interpretasi:** MAE Model A CV-2018 8,062 dan MAE 2019 49,335; B robust 18/19 dan IF 19/19 onset match 24 jam; `p=0.139` kontrol shift IF berarti hasil tidak kuat melampaui kebetulan, dan 474 episode unmatched bukan otomatis false positive. Tidak ada blind 2019, confusion matrix, per-class atau nilai validasi lapangan. Jangan menambahkan angka baru hanya dari tebakan. Diagram utama ada di `assets/`, render dari README root.

Audit provenance terinci: [Model Card](../docs/id/model_card.md) dan [Metodologi](../docs/id/methodology.md). Untuk checksum file mentah lihat `final_manifest.json`; SHA GitHub objek tidak boleh disamakan dengan SHA-256 data.
