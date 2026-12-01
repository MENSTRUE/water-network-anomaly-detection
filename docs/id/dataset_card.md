# Dataset Card — BattLeDIM/L-TOWN (ID)

## Identitas & hak penggunaan

- Judul resmi: **Dataset of BattLeDIM: Battle of the Leakage Detection and Isolation Methods**; penyedia rekaman: konsorsium BattLeDIM/KIOS dan kontributor pada Zenodo.
- Rekaman/version yang digunakan: **Zenodo 4017659**, DOI <https://doi.org/10.5281/zenodo.4017659>; rilis arsip 2020. Mirror proyek yang digunakan di Kaggle: `/kaggle/input/datasets/loliwibu/waterusage-anomaly-dataset` (CSV) dan `/kaggle/input/datasets/loliwibu/battledim-official-event-metadata` (YAML/README). **Kaggle adalah lokasi kerja/mirror, bukan sumber asli.**
- Lisensi dataset: **CC BY 4.0** menurut metadata katalog NLM yang menunjuk rekaman tersebut; halaman rekaman Zenodo tetap harus dicek ketika memakai ulang atau meredistribusi materi. Atribusi: BattLeDIM, penulis dari rekaman DOI, tautan DOI, modifikasi yang dibuat.
- Lisensi **kode repository** berbeda: `LICENSE` masih bertuliskan `LICENSE NOT YET SELECTED`, jadi izin reuse kode **belum diberikan** secara eksplisit.
- Tanggal unduh masing-masing CSV, versi Kaggle mirror, lisensi mirror, bukti hak distribusi checkpoint: **belum diverifikasi**.

## Unit pengamatan dan integritas

| Sumber per tahun | Baris | Kolom numerik | Kegunaan |
|---|---:|---:|---|
| `YYYY_Leakages.csv` | 105.120 | 14 (2018), 23 (2019) | Target Model A: jumlah debit pipa (m³/h); **tidak** menjadi fitur |
| `YYYY_SCADA_Flows.csv` | 105.120 | 3 | Fitur sensor; m³/h |
| `YYYY_SCADA_Levels.csv` | 105.120 | 1 | Fitur sensor; meter |
| `YYYY_SCADA_Pressures.csv` | 105.120 | 33 | Fitur sensor; meter head sesuai README resmi |
| `YYYY_SCADA_Demands.csv` | 105.120 | 82 | Diaudit, tidak dipakai model final; satuan L/h |

Rekaman berinterval **5 menit**, dua tahun × 105.120 timestamp; 2018 dan 2019 **tidak otomatis** merupakan 210.240 sampel training. Audit sumber di [`reports/source_schema_audit.csv`](../../reports/source_schema_audit.csv) menandai missing rate 0 per tabel; kode memeriksa monotonicity, duplikat timestamp dan keselarasan index. Pemeriksaan duplikat pola sensor/near-duplicate lintas periode belum ada secara formal; **belum diverifikasi**, bukan diasumsikan tidak ada.

`dataset_configuration.yaml` mencatat **33 kejadian**: 14 onset pada 2018 dan 19 pada 2019, abrupt/incipient, dengan pipe ID, waktu mulai/akhir, diameter dan peak. Itu **metadata evaluasi**, bukan kelas klasifikasi yang dilatih. `2018_SCADA.xlsx` menyalin data dari 4 CSV SCADA 2018 sehingga bukan sumber observasi independen.

MD5 metadata resmi: `dataset_configuration.yaml` `48486401f5b4d0447023f5ce5d242c52`; `README.txt` `7ad5cdc2eebfe78197a3412e80d07ddc` (lolos pemeriksaan run historis). SHA-256 untuk **10 CSV tepat** ada di [`reports/final_manifest.json`](../../reports/final_manifest.json) → `source_sha256_model_a`. Setiap restorasi harus membandingkan hash file **byte-for-byte**, bukan hanya nama file.

## Lokasi yang diketahui (bukan jaminan backup)

- Asal resmi: <https://zenodo.org/records/4017659>.
- Kaggle CSV: `/kaggle/input/datasets/loliwibu/waterusage-anomaly-dataset`.
- Kaggle metadata: `/kaggle/input/datasets/loliwibu/battledim-official-event-metadata`.
- Folder lokal yang pernah diperiksa di Windows: `D:\porto\100 day\Environment_Datasets\Day46_UsagePattern_Anomaly_WaterNetwork\` (3 CSV SCADA 2019 dan file lain ditemukan saat sesi sebelumnya); ada salinan staging di `D:\porto\100 day\Environment_Datasets\_Kaggle_Ready_Day46_47\Full_Staging_20261126_082127\...`.
- `docs/DATASET_REGISTRY.md` dan `docs/DATASET_PATHS.txt` adalah **inventaris historis** bertanda `NOT VERIFIED`, bercampur rujukan LeakDB yang **bukan** dataset training final. Jangan jadikan lokasi tersebut sumber kebenaran.
- **Backup kedua di drive lain/offline/cloud terpisah: belum diverifikasi.** Dua folder pada drive D: tidak memenuhi ketahanan terhadap kegagalan drive.

## Cari kembali tanpa download ulang (PowerShell)

```powershell
$root = 'D:\porto\100 day\Environment_Datasets'
$names = @('2019_SCADA_Flows.csv','2019_SCADA_Levels.csv','2019_SCADA_Pressures.csv')
Get-ChildItem -LiteralPath $root -Recurse -File | Where-Object Name -In $names |
  Select-Object Name, FullName, Length
```

Urutan **restore**: (1) file lokal dan SHA-256 → (2) backup kedua dengan hash yang sama → (3) dataset Kaggle existing → (4) Zenodo resmi jika semuanya hilang. Jangan meletakkan data mentah di GitHub. Perintah hash: `Get-FileHash -LiteralPath 'D:\...9_SCADA_Flows.csv' -Algorithm SHA256`; cocokkan dengan JSON manifest. File YAML di Windows juga tersedia dari unggahan sebelumnya, tetapi jalur dan pencadangan kedua belum dipastikan.

## Splits & risiko

- **Model A:** 2018 CV expanding-window tiga fold dengan gap 288 (1 hari), input 37 sensor current atau 189 fitur temporal kandidat; pilih berdasarkan rerata MAE 2018 saja. Full 2018 refit; 2019 hanya eksploratif.
- **Model B:** Jan–Jun 2018 fit (52.116 baris fitur), Jul–Des 2018 kalibrasi (52.992), 2019 105.108 skor; enam jam menggabungkan episode, 24 jam mencocokkan onset.
- Data training **sudah mengandung leak**, beberapa leak masih aktif saat event baru dimulai; pairing alarm bukan bukti sebab–akibat. Tidak ada leakage target sebagai fitur, tetapi kemungkinan drift/sensor confounding dan evaluasi berulang 2019 harus dilaporkan.

## Referensi

- [Zenodo DOI](https://doi.org/10.5281/zenodo.4017659)
- [Katalog dataset NLM](https://datasetcatalog.nlm.nih.gov/dataset?q=0002055718) untuk indikasi lisensi CC BY 4.0
- [Manifest sumber dan metrik](../../reports/final_manifest.json)
