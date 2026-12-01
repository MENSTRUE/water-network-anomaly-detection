# Water Network Anomaly Detection — Day 46/100

**Penelitian reproduktif + dashboard replay lokal** terhadap BattLeDIM/L-TOWN. Bahasa utama: **Indonesia**. [English documentation](docs/en/README.md) · [Pusat dokumentasi](docs/README.md).

> **Batas klaim:** Ini *research demonstrator*, bukan alarm kebocoran tervalidasi, bukan sistem SCADA langsung, dan **tidak siap deployment operasional**. Data 2019 sudah diperiksa pada iterasi sebelumnya sehingga **bukan blind test**.

## Ringkasan eksekutif

Penelitian memisahkan dua persoalan: **Model A** memperkirakan jumlah debit kebocoran simulasi (m³/jam); **Model B** memberi skor perubahan tidak lazim pada 37 sensor SCADA. UI lokal mengunggah tiga CSV historis dan menampilkan inferensi dari **tiga checkpoint asli** yang sudah dilacak dengan SHA-256. Hasil Model A buruk saat dipindahkan dari 2018 ke 2019; kecocokan waktu alarm Model B tinggi tetapi kontrol penggeseran alarm tidak memberikan bukti kuat keunggulan terhadap kebetulan.

## Masalah, pengguna, tujuan, dan batasan

- **Masalah:** perubahan sensor jaringan air bisa terkait kebocoran, namun kejadian bertumpuk, drift antartahun, dan beban alarm membuat interpretasi sulit.
- **Pengguna:** peneliti ML, mahasiswa, reviewer portofolio, dan engineer yang ingin mereproduksi eksperimen **simulasi**.
- **Tujuan:** membandingkan regresi dengan baseline dan deteksi anomali, melaporkan keterbatasan, serta menjalankan replay checkpoint tanpa retraining.
- **Bukan tujuan:** lokalisasi pipa, pengukuran debit operasional, klasifikasi kebocoran yang tervalidasi, pengendalian pompa/katup, prediksi waktu nyata, layanan publik, atau integrasi SCADA hidup.

## Before → Now → Next

| Tahap | Bukti / kegiatan |
|---|---|
| Before | Eksperimen V5 membandingkan regresi; distribusi target 2018→2019 bergeser signifikan. |
| Now | Notebook gabungan final; Model A + dua detektor Model B; metadata 33 kejadian; kontrol 200 penggeseran; API FastAPI + UI replay lokal; 8 unit test tercatat lulus pada run Windows pengguna. |
| Next | Uji API end-to-end atas CSV asli dengan catatan output, validasi pada jaringan independen, evaluasi beban alarm dan lisensi artefak, lalu pemulihan lingkungan bersih. **Belum selesai.** |

## Status fitur berdasarkan bukti

| Fitur | Status | Bukti |
|---|---|---|
| Notebook riset + artefak | **Tersedia; run Kaggle historis tercatat PASS** | `notebooks/Day46_WaterNetwork_FINAL_Research.ipynb`, `reports/` |
| Checkpoint Model A, robust, Isolation Forest | **Tersedia di GitHub** | `models/*.joblib`, manifest SHA |
| API lokal, halaman dashboard, health | **Berjalan pada sesi Windows yang dilaporkan** | `backend/app.py`, `frontend/`, log HTTP 200 + 8 test PASS |
| Upload CSV → hasil inference end-to-end | **Diimplementasikan, belum ada bukti hasil upload CSV asli** | `POST /api/analyze`; butuh smoke test nyata |
| Alarm leak yang tervalidasi | **Tidak ada** | 2019 eksploratif; kontrol 200 shift |
| Public deployment/auth/SCADA langsung | **Tidak diimplementasikan** | hanya `127.0.0.1`, tidak ada autentikasi |

## Arsitektur dan alur data

```mermaid
flowchart LR
  A[CSV SCADA resmi 2018/2019] --> N[Notebook Kaggle: audit / train / evaluate]
  M[YAML + README resmi] --> N
  N --> R[reports/ dan 3 joblib]
  C[CSV flow + level + pressure dari pengguna] --> API[FastAPI: parse / validasi / irisan]
  R --> API
  API --> F[37 sensor; Model A constant-mean]
  API --> G[74 fitur kausal; robust + Isolation Forest]
  F --> UI[Dashboard lokal]
  G --> UI
```

**Model A:** target jumlah kebocoran per-pipa asli pada waktu yang sama; model CV-2018 terpilih adalah `DummyRegressor(strategy='mean')`, sehingga output estimasinya hampir konstan. **Model B:** 37 delta 5 menit + 37 deviasi dari rerata 12 pengamatan *sebelumnya*, tanpa target kebocoran sebagai fitur. Keduanya **tidak digabungkan** menjadi peluang kebocoran.

## Dataset dan pemisahan

| Komponen | Bukti |
|---|---|
| Sumber | [BattLeDIM Zenodo 4017659](https://doi.org/10.5281/zenodo.4017659), dataset simulasi L-TOWN (rilis 2020) |
| CSV | 10 file: 2018/2019 × Leakages, SCADA_Flows, Levels, Pressures, Demands |
| Resolusi | 105.120 timestamp per tahun, interval 5 menit |
| Sensor Model A/B | 33 pressure + 3 flow + 1 level = **37**; 82 demand/tahun diaudit tetapi tidak masuk fitur model final |
| Label Model A | Total leakage m³/h = jumlah kolom `Leakages.csv` pada timestamp; 14 kolom 2018, 23 kolom 2019 |
| Label event | 33 onset resmi: 14 pada 2018, 19 pada 2019, jenis abrupt/incipient; **hanya untuk evaluasi** |
| Split Model A | 3 chronological expanding CV 2018, gap 288 baris; 2019 exploratory reused |
| Split Model B | 2018 Jan–Jun fit, Jul–Des kalibrasi threshold persentil 99; 2019 exploratory reused |
| Kebocoran/leakage risk | Train/kalibrasi 2018 **mengandung kebocoran**; 2019 pernah ditinjau; kebocoran terus berlangsung dan tumpang tindih |

**Lisensi dataset:** katalog metadata NLM menyebut **CC BY 4.0** untuk rekaman ini; cek juga rekaman Zenodo saat redistribusi. Lisensi **kode proyek belum dipilih** (`LICENSE` masih placeholder tanpa hibah izin). Dataset mentah **tidak** disimpan di repository. Baca [Dataset Card](docs/id/dataset_card.md) untuk hash, lokasi dan urutan pemulihan.

## Hasil penelitian yang dapat diaudit

| Ukuran | Hasil | Sumber |
|---|---:|---|
| Model A CV-2018 MAE | 8,062 m³/h | `reports/model_a_2018_model_selection.csv` |
| Model A exploratory-2019 MAE / R² | 49,335 m³/h / **−2,396** | `reports/model_a_summary.json` |
| Robust onset match / median delay | 18/19 / 7,625 jam | `reports/event_matching_summary.csv` |
| Isolation Forest onset match / median delay | 19/19 / 9,5 jam | laporan yang sama |
| Episode tidak cocok (robust / IF) | 581 / 474 | laporan yang sama |
| Kontrol 200 shift, p empiris (robust / IF) | 0,945 / 0,139 | `reports/chance_alignment_control_summary.csv` |

**19/19 ≠ akurasi 100%.** Episode alarm cocok waktu dalam 24 jam, tanpa atribusi kausal, dengan jeda kelompok alarm 6 jam; episode tidak cocok **bukan** false positive terverifikasi. Kontrol shift IF menghasilkan p≈0,139 sehingga tidak cukup kuat untuk klaim unggul atas alarm yang kebetulan bertepatan.

![Perubahan distribusi target antar tahun](assets/distribution_shift.png)
*Distribusi 2018 dan 2019 tidak sama; ini menjelaskan mengapa estimasi Model A gagal transfer.*

![Diagnosis regresi Model A](assets/model_a_diagnostics.png)
*Galat pada evaluasi eksploratif 2019, bukan hasil blind test.*

![Hit vs beban alarm](assets/hit_vs_alarm_burden.png)
*Pencocokan onset harus dibaca bersama beban episode yang tidak cocok.*

![Kejadian yang cocok dalam jendela 24 jam](assets/event_onset_hit_fraction.png)
*Kecocokan temporal bukan precision/recall deteksi kebocoran operasional.*

![Proporsi alarm tiap bulan](assets/monthly_alert_fractions.png)
*Drift alarm bulanan pada data eksploratif 2019.*

## Instalasi Windows dan inference **tanpa training ulang**

Prasyarat: Windows PowerShell, Git, Python 3.11 yang berfungsi, koneksi untuk `pip install` pertama kali. Kode pernah dijalankan di Windows; reproduksi pada **lingkungan bersih belum diverifikasi**. Semua model sudah ada di `models/` repo, jadi **jangan download dataset untuk membuka dashboard**.

```powershell
 git clone https://github.com/MENSTRUE/water-network-anomaly-detection.git
 cd water-network-anomaly-detection
 py -3.11 -m venv .venv
 & .\.venv\Scripts\python.exe -m pip install -r backend
equirements.txt
 & .\.venv\Scripts\python.exe -m pytest -q tests
 & .\.venv\Scripts\python.exe -c "import sys; sys.path.insert(0,'backend'); from app import get_models; print(list(get_models()))"
 & .\.venv\Scripts\python.exe -m uvicorn app:app --app-dir backend --host 127.0.0.1 --port 8000
```

Dashboard: <http://127.0.0.1:8000/> · OpenAPI: <http://127.0.0.1:8000/docs> · `GET /api/health`. Upload `YYYY_SCADA_Flows.csv`, `YYYY_SCADA_Levels.csv`, `YYYY_SCADA_Pressures.csv` **tahun yang sama**; 13–1200 baris berurutan, default 288, skor dimulai baris ke-13. **Backend membaca keseluruhan CSV sebelum memotong rentang baris**; batas **28 MiB per file**. File Demands dan Leakages bukan input API.

`GET /api/info` menampilkan kontrak dan metrik; `POST /api/analyze?start_row=0&rows=288` menggunakan *multipart fields* `flows`, `levels`, `pressures`. Contoh PowerShell dan pemeriksaan checksum: [Deployment & inference](docs/id/deployment.md), [Model card](docs/id/model_card.md).

## Reproducibility dan pemulihan

- **Jalur 1 tanpa retraining:** clone commit → hash/checkpoint → tes → API → upload CSV lokal asli → catat hasil; lihat [runbook](docs/id/recovery.md).
- **Jalur 2 training ulang:** cek CSV lokal/backup dahulu → validasi hash → siapkan dua Kaggle Inputs → notebook final → evaluasi dan ZIP → bandingkan artefak; lihat [reproducibility](docs/id/reproducibility.md).
- **Backup:** GitHub adalah salinan kode/checkpoint kecil, **bukan** backup lengkap data asli. Backup kedua eksternal/offline belum terverifikasi. Simpan SHA, commit SHA, artefak Kaggle dan prosedur restore.

## Keamanan, risiko, dan FAQ

- Server **localhost saja** tanpa autentikasi, rate limit, atau perlindungan produksi; **jangan expose `0.0.0.0`/internet**.
- `joblib.load` dapat mengeksekusi kode saat memuat file berbahaya. Backend cek SHA-256 dari manifest lokal terlebih dulu, tetapi manifest dan file ada dalam repo yang sama; keamanan bergantung pada **kepercayaan terhadap commit dan sumbernya**.
- CSV diunggah dan diproses di server lokal; tidak ada penyimpanan permanen yang disengaja dalam kode endpoint, tetapi tata kelola data sungguhan belum diaudit.
- `GET /favicon.ico` bisa 404: hanya ikon tab, tidak mengganggu API.
- **FAQ — Kenapa Model A konstan?** Karena pemilihan CV-2018 memilih mean baseline; bukan masalah UI.
- **FAQ — Apakah sudah production-ready?** Tidak. Butuh validasi pada jaringan lain, pengurangan alarm, autentikasi, hardening, monitoring, SOP keselamatan.

## Roadmap terukur

1. **P0**: jalankan dan simpan hasil `POST /api/analyze` dengan CSV asli; periksa parity beberapa timestamp dengan ekspor notebook.
2. **P1**: uji lingkungan Windows bersih dan dokumentasikan versi Python/dependency, cek SHA dari mirror independen.
3. **P1**: konfirmasi sumber dan kebijakan lisensi kode/checkpoint; buat backup kedua offline yang tervalidasi.
4. **P2**: jika ingin research lanjut, desain evaluasi pada jaringan/waktu independen dengan alarm burden yang disepakati sebelum eksperimen.

## Peta dokumentasi dan atribusi

- [Indeks dokumentasi](docs/README.md) · [Dataset Card](docs/id/dataset_card.md) · [Model Card](docs/id/model_card.md) · [Metodologi & evaluasi](docs/id/methodology.md) · [Arsitektur API](docs/id/architecture.md)
- [Instalasi/deployment](docs/id/deployment.md) · [Reproduksi](docs/id/reproducibility.md) · [Backup & disaster recovery](docs/id/recovery.md) · [Quality gate audit](docs/id/audit.md)
- [Aturan coding agent](AGENTS.md) · [Frontend](frontend/README.md) · [Backend](backend/README.md) · [Model registry](models/README.md) · [Notebook](notebooks/README.md) · [Reports](reports/README.md) · [Assets](assets/README.md) · [Scripts](scripts/README.md).

**Sitasi data:** *Dataset of BattLeDIM: Battle of the Leakage Detection and Isolation Methods*, Zenodo (2020), DOI [10.5281/zenodo.4017659](https://doi.org/10.5281/zenodo.4017659); atribusi penulis lengkap lihat rekaman resmi. **Lisensi proyek belum diputuskan:** baca `LICENSE` sebelum reuse code/weights.
