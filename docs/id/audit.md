# Audit Bukti dan Quality Gate (ID)

**Titik audit:** `main` commit `bf406dedd1e91db642da0c07f39f14e5da1d96d4` (2026-12-01), kode sumber & laporan ditinjau melalui GitHub connector. Standar: [MENSTRUE/documentation](https://github.com/MENSTRUE/documentation/blob/main/prompts/MASTER_PROMPT_DOKUMENTASI.md). Pemeriksaan ini **bukan** audit keamanan eksternal atau rerun training baru.

| Klaim | Bukti | Status | Risiko/catatan |
|---|---|---|---|
| 10 CSV, 105.120 baris/tahun | `reports/source_schema_audit.csv`; notebook | **PASS historis** | source archive lokal tidak dibaca ulang saat audit doc |
| Data asli + official onset 33 | YAML md5 di notebook, `reports/official_33_leak_events.csv` | **PASS historis** | tanggal akses pasti belum direkam |
| Mean baseline terpilih A | `reports/model_a_summary.json`, selection CSV, joblib | **PASS** | output hampir konstan; transfer buruk |
| 19/19 IF match event | `reports/event_matching_summary.csv` | **PASS sebagai hit-window** | **bukan accuracy/recall kausal** |
| Kontrol 200 shift | `reports/chance_alignment_control_summary.csv` | **PASS** | p IF ≈0,139: tidak meyakinkan |
| Tiga checkpoint di repo | tree `models/`, manifest SHA | **PASS keberadaan**, hash runtime PASS log sebelumnya | GitHub object SHA ≠ SHA-256 blob; log pemuatan Windows tersedia, bukan audit mesin baru |
| FastAPI dan static UI | kode `backend/app.py`, `frontend/`, log 200 | **PASS historis** | belum security-reviewed |
| 8 unit test | `tests/test_logic.py`, log 8 passed | **PASS historis** | **menggunakan fake model fixture**, tidak membuktikan performa model asli |
| API upload CSV asli end-to-end | endpoint tersedia | **UNKNOWN** | belum ada respons JSON nyata yang diaudit |
| Dataset license CC BY 4.0 | katalog NLM dan Zenodo | **INDIKASI TERKONFIRMASI KATALOG** | review izin redistribusi spesifik, termasuk checkpoint, masih perlu |
| Code license | `LICENSE` placeholder | **FAIL untuk reuse license** | tidak boleh mengklaim MIT/Apache |
| Backup kedua terpisah dan restore drill | tidak ada bukti | **UNKNOWN** | single point of failure |
| Public deployment / production | kode hanya localhost | **NOT IMPLEMENTED** | jangan klaim ready |

## Ketidaksesuaian dokumentasi lama

- `docs/DATASET_REGISTRY.md` dan `docs/DATASET_PATHS.txt` masih menuliskan `NOT_VERIFIED`/`BLOCKED` dan path LeakDB historis; **jangan hapus**, tetapi [Dataset Card](dataset_card.md) dan manifest run final menjadi rujukan untuk dataset yang benar-benar digunakan.
- README lama terlalu ringkas dan belum memuat langkah restore kedua serta model card detail; dokumentasi baru menambah konteks tanpa mengubah model.
- Kalimat Model A 'estimates' harus dibaca sebagai **baseline konstan** yang bukan estimator akurat lintas tahun.
- Nav `#replay` adalah scroll/hash anchor, bukan route app terpisah; `/docs` adalah OpenAPI server.
- Screenshot UI `assets/Screenshot 2026-12-01 075129.png` dan `...075142.png` **tersedia tetapi belum diberi catatan provenance capture yang lengkap**. Jangan sebut sebagai bukti inferensi berhasil tanpa output.

## Quality gate dokumentasi

- Struktur dan semua internal **relative Markdown links** pada paket dokumen: diuji otomatis terhadap struktur GitHub yang diaudit + file dokumen baru.
- Referensi angka: bersumber dari JSON/CSV, tidak dimodifikasi.
- Gambar yang dirender README: hanya aset `assets/` nyata yang tercantum di tree.
- Notebook/CSV/checkpoint/kode: **tidak diubah** oleh paket dokumentasi.
- Bahasa: README utama Indonesia; dokumentasi Inggris paralel tersedia untuk domain utama.
- Verifikasi URL eksternal: sumber GitHub/Zenodo/NLM dapat dirujuk; status uptime di kemudian hari **tidak dijamin**.
- Rekomendasi tindakan: tambah output smoke-test API nyata, backup kedua + restore drill, tetapkan lisensi kode, lock dependency bersih.
